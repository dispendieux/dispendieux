<div align="center">

<img src="assets/banner.svg" alt="Yusei — DevSecOps et Blue Team, du commit au SOC" width="100%"/>

</div>

```console
yusei@soc:~$ whoami
Yusei — DevSecOps & Blue Team

yusei@soc:~$ cat formation.txt
Master Expert en Informatique et Systèmes d'Information
option Cybersécurité

yusei@soc:~$ cat mission.txt
J'intègre la sécurité à chaque étape : du commit au SOC.
```

<p align="center">
  <img src="assets/hero.svg" alt="Yusei au poste : pipeline DevSecOps, carte des menaces Wazuh et radar ZAP" width="100%"/>
</p>

<p align="center">
  <img src="assets/cert-ceh.svg" alt="CEH certifié" height="44"/>
  &nbsp;
  <img src="assets/cert-secplus.svg" alt="CompTIA Security+ certifié" height="44"/>
</p>

## `> ls projets/`

| Projet | Ce qu'il prouve | État |
| --- | --- | --- |
| **[secure-pipeline](https://github.com/dispendieux/secure-pipeline)** | Chaîne CI réutilisable : Gitleaks, Semgrep, Trivy vérifié par signature, politiques OPA/Rego testées | 🟢 en ligne |
| **[vuln-lab](https://github.com/dispendieux/vuln-lab)** | Appli volontairement vulnérable : pipeline rouge → vert, 22 alertes triées (9 réelles, 1 faux positif, IDOR raté par les outils) | 🟢 en ligne |
| **[portfolio-site](https://github.com/dispendieux/portfolio-site)** | [pf2xgzlj.com](https://pf2xgzlj.com) : image signée (Sigstore) + SBOM attesté, vérifiée par le serveur avant déploiement, attaquée par OWASP ZAP | 🟢 en ligne |
| **[infra-vps](https://github.com/dispendieux/infra-vps)** | VPS durci en Ansible, testé et attaqué en CI, surveillé par mon SOC via un tunnel WireGuard dédié | 🟢 en ligne |
| **homelab-soc** | Proxmox, réseaux segmentés, SIEM Wazuh qui surveille la production ; scénarios MITRE ATT&CK en cours | 🛠️ en cours |
| **vpn-lab** | Mon VPN : WireGuard + kill switch, administration via Tor uniquement, DNS filtrant, mode camouflé | 🟢 en service |

## `> cat stack.txt`

`Gitleaks` `Semgrep` `Trivy` `Syft` `cosign` `OPA/Conftest` `OWASP ZAP` `GitHub Actions` `Docker` `Caddy` `Ansible` `Proxmox` `Wazuh` `Linux`

## `> cat /var/log/security-posture`

<p align="center">
  <img src="assets/security-status.svg" alt="État de sécurité de mes dépôts, régénéré chaque jour par une GitHub Action" width="100%"/>
</p>

<sub>Panneau régénéré chaque jour par <a href=".github/workflows/security-status.yml">une GitHub Action</a> maison : Python sans dépendance, actions épinglées par SHA de commit, permissions minimales.</sub>
