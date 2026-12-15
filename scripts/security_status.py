#!/usr/bin/env python3
"""Génère assets/security-status.svg : l'état de sécurité de mes dépôts.

Stdlib uniquement (aucune dépendance à installer, donc aucune dépendance
à compromettre). Données lues : dernier run CI de la branche par défaut
(API GitHub) et score OpenSSF Scorecard (api.securityscorecards.dev).
Un projet sans code public est affiché « hors GitHub ».
"""
import datetime as dt
import json
import os
import pathlib
import urllib.error
import urllib.request
from xml.sax.saxutils import escape

ROOT = pathlib.Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / "scripts" / "repos.json").read_text(encoding="utf-8"))
OUT = ROOT / "assets" / "security-status.svg"
TOKEN = os.environ.get("GITHUB_TOKEN", "")

G, C, M, R, Y = "#00ff9c", "#00e5ff", "#ff2bd6", "#ff3b5c", "#ffd166"
MUTED = "#5b6b8c"


def get(url, auth=False):
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "security-status"})
    if auth and TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.load(r)
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
        return None


def repo_status(owner, name, external=False):
    if external:
        return {"state": "soon"}
    info = get(f"https://api.github.com/repos/{owner}/{name}", auth=True)
    if not info or info.get("private"):
        return {"state": "soon"}
    branch = info.get("default_branch", "main")
    runs = get(f"https://api.github.com/repos/{owner}/{name}/actions/runs?branch={branch}&status=completed&per_page=1", auth=True) or {}
    run = (runs.get("workflow_runs") or [None])[0]
    if run is None:
        ci = ("aucun run", MUTED)
    elif run.get("status") != "completed":
        ci = ("en cours", Y)
    elif run.get("conclusion") == "success":
        ci = ("vert", G)
    else:
        ci = ("rouge", R)
    sc = get(f"https://api.securityscorecards.dev/projects/github.com/{owner}/{name}") or {}
    score = sc.get("score")
    return {"state": "live", "ci": ci, "score": score, "pushed": (info.get("pushed_at") or "")[:10]}


def render(rows):
    w, row_h, top = 860, 44, 92
    h = top + row_h * len(rows) + 56
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="État de sécurité de mes dépôts">',
         '<defs><filter id="g" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>',
         f'<linearGradient id="e" x1="0" x2="1"><stop offset="0" stop-color="{M}"/><stop offset="0.5" stop-color="{C}"/><stop offset="1" stop-color="{G}"/></linearGradient></defs>',
         f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="12" fill="#03050a" stroke="url(#e)" stroke-width="1.5"/>',
         '<g font-family="monospace">',
         f'<text x="28" y="40" font-size="17" font-weight="700" fill="#eefff8">SECURITY POSTURE <tspan fill="{G}">// LIVE</tspan></text>',
         f'<circle cx="{w-34}" cy="34" r="5" fill="{G}" filter="url(#g)"><animate attributeName="opacity" values="1;0.25;1" dur="1.4s" repeatCount="indefinite"/></circle>',
         f'<text x="28" y="74" font-size="11" letter-spacing="1.5" fill="{MUTED}">DÉPÔT</text>',
         f'<text x="330" y="74" font-size="11" letter-spacing="1.5" fill="{MUTED}">PIPELINE</text>',
         f'<text x="470" y="74" font-size="11" letter-spacing="1.5" fill="{MUTED}">OPENSSF SCORECARD</text>',
         f'<text x="{w-28}" y="74" text-anchor="end" font-size="11" letter-spacing="1.5" fill="{MUTED}">DERNIER PUSH</text>']
    for i, (repo, st) in enumerate(rows):
        y = top + i * row_h
        s.append(f'<line x1="28" y1="{y-4}" x2="{w-28}" y2="{y-4}" stroke="#1c2540"/>')
        s.append(f'<text x="28" y="{y+18}" font-size="14" font-weight="700" fill="{C}">{escape(repo["name"])}</text>')
        s.append(f'<text x="28" y="{y+33}" font-size="10.5" fill="{MUTED}">{escape(repo["label"])}</text>')
        if st["state"] == "soon":
            s.append(f'<text x="330" y="{y+22}" font-size="12" fill="{MUTED}">◌ hors GitHub</text>')
            s.append(f'<rect x="470" y="{y+12}" width="240" height="8" rx="4" fill="#111a2e"/>')
            s.append(f'<text x="{w-28}" y="{y+22}" text-anchor="end" font-size="12" fill="{MUTED}">—</text>')
            continue
        label, col = st["ci"]
        s.append(f'<circle cx="336" cy="{y+18}" r="5" fill="{col}" filter="url(#g)"/>')
        s.append(f'<text x="348" y="{y+22}" font-size="12" font-weight="700" fill="{col}">{escape(label)}</text>')
        s.append(f'<rect x="470" y="{y+12}" width="240" height="8" rx="4" fill="#111a2e"/>')
        if isinstance(st["score"], (int, float)):
            sc = max(0.0, min(10.0, float(st["score"])))
            col2 = G if sc >= 7 else (Y if sc >= 4 else R)
            s.append(f'<rect x="470" y="{y+12}" width="{24*sc:.0f}" height="8" rx="4" fill="{col2}" filter="url(#g)"/>')
            s.append(f'<text x="722" y="{y+21}" font-size="12" font-weight="700" fill="{col2}">{sc:.1f}</text>')
        else:
            s.append(f'<text x="722" y="{y+21}" font-size="11" fill="{MUTED}">n/d</text>')
        s.append(f'<text x="{w-28}" y="{y+22}" text-anchor="end" font-size="12" fill="#cfd8ea">{escape(st["pushed"])}</text>')
    s.append(f'<text x="28" y="{h-22}" font-size="10.5" fill="{MUTED}">généré le {now} par une GitHub Action · actions épinglées par SHA · zéro dépendance</text>')
    s.append('</g></svg>')
    return "\n".join(s)


def main():
    rows = [(r, repo_status(CFG["owner"], r["name"], r.get("external", False))) for r in CFG["repos"]]
    OUT.write_text(render(rows), encoding="utf-8")


if __name__ == "__main__":
    main()
