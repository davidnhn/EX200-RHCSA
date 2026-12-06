# Topologie EX02

| VM | IPv4 | IPv6 | Usage de séance |
| --- | --- | --- | --- |
| exam01 | 10.200.20.21/24 | fd52:4853:4100:20::21/64 | Cible sous RHEL 10. |
| server02 | 10.200.20.12/24 | fd52:4853:4100:20::12/64 | Pair de test et réception. |
| infra01 | 10.200.20.10/24 | fd52:4853:4100:20::10/64 | DNS, temps, dépôts signés, NFS et témoins selon le jeu. |

Un seul adaptateur par VM, sur rhcsa-exam, aucun accès extérieur. SSH en TCP 22, HTTP d’atelier 18202 et statut 18402 lorsque demandés. Le stockage physique reste hors périmètre de la séance. L’évaluateur fournit les identités locales, chemins stables et clés publiques éventuelles par un canal indépendant. Aucun média d’installation n’est distribué par ce dossier.
