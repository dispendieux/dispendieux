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
| **secure-pipeline** | Chaîne CI réutilisable : Gitleaks, Semgrep, Trivy, SBOM, signature cosign, politiques OPA | 🛠️ en construction |
| **vuln-lab** | Appli volontairement vulnérable : pipeline rouge → vert et tri documenté des findings | 🛠️ en construction |
| **portfolio-site** | Mon site, déployé seulement si tous les scans passent, testé par OWASP ZAP en ligne | 🛠️ en construction |
| **infra-vps** | VPS durci en code : Ansible, Caddy, Docker, supervision | 🛠️ en construction |
| **homelab-soc** | Cluster Proxmox, SOC Wazuh, VPN : détection et scénarios MITRE ATT&CK | 🛠️ en construction |

## `> cat stack.txt`

`Gitleaks` `Semgrep` `Trivy` `Syft` `cosign` `OPA/Conftest` `OWASP ZAP` `GitHub Actions` `Docker` `Caddy` `Ansible` `Proxmox` `Wazuh` `Linux`

## `> cat /var/log/security-posture`

<p align="center">
  <img src="assets/security-status.svg" alt="État de sécurité de mes dépôts, régénéré chaque jour par une GitHub Action" width="100%"/>
</p>

<sub>Panneau régénéré chaque jour par <a href=".github/workflows/security-status.yml">une GitHub Action</a> maison : Python sans dépendance, actions épinglées par SHA de commit, permissions minimales.</sub>
