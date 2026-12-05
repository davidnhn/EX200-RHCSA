# Bibliothèque Bash du laboratoire

Les fonctions sont chargées par les scripts depuis le chemin du dépôt. Les messages vont sur stderr, sauf le rapport d’assertions et les valeurs rendues volontairement. Codes usuels. 0 signifie succès, 1 une assertion non satisfaite, 2 un mauvais appel, 3 un refus de garde ou un contrôle indisponible.

| Module et fonction | Paramètres et retour | Effets et limites |
| --- | --- | --- |
| `common.sh` · `lab_log` | Niveau et message, retour de `printf` | Écrit une ligne sur stderr. Passer des libellés sans secrets. |
| `common.sh` · `lab_usage` | Message, retour 2 | Signale un appel incorrect. |
| `common.sh` · `lab_workspace` | Dossier existant, absolu canonique sur stdout ou 2 | Refuse certains dossiers larges et un lien comme dernier composant. Sert aux validateurs en lecture seule. |
| `assertions.sh` · `lab_report_start` | Aucun argument, retour 0 | Initialise les deux compteurs du processus. |
| `assertions.sh` · `lab_expect` | Libellé et commande avec arguments | Enregistre son code et poursuit la collecte. La commande passée définit les éventuels effets de sonde. |
| `assertions.sh` · `lab_report_end` | Aucun argument, retour 1 si vide ou en échec | Affiche le total et le nombre d’échecs. |
| `environment.sh` · `lab_identity_matches` | OS, major, virtualisation, UUID observé, propriétaires/mode, marque, identifiant de lab, rôle et UUID attendu | Comparaison pure, 0 ou 1. La marque place ces trois derniers champs sur des lignes distinctes. |
| `environment.sh` · `lab_require_target` | Identifiant de lab, rôle Linux, UUID DMI | Vérifie root, RHEL 10, VirtualBox, DMI et `/etc/rhcsa-lab-id` en root:600. Retour 3 sur incertitude. Une marque locale ne constitue pas une attestation cryptographique. |
| `network.sh` · `lab_network_matches` | Interface et MAC attendus, interface et MAC lus, routes par défaut | Comparaison pure, 0 ou 1. |
| `network.sh` · `lab_require_isolated_interface` | Interface, MAC | Lit sysfs et les routes IPv4/IPv6 principales. Retour non nul en cas d’écart. Compléter avec contrôle VirtualBox, DNS et essais depuis le pair. |
| `storage.sh` · `lab_blank_disk_matches` | Lien inventorié, taille attendue en octets, ID_PATH attendu, type, taille, arbre lsblk, ID_PATH, signatures, ascendance de la racine et nœud bloc | Comparaison pure, 0 ou 1. Refuse les descendants et exige une racine dont l’ascendance est connue. |
| `storage.sh` · `lab_require_blank_disk` | Lien absolu `/dev/disk/by-id/`, taille et ID_PATH explicitement inventoriés | Lit bloc, montages, signatures, swap, PV et holders. Le cycle de création des partitions sera couvert au lot 5. Corréler manuellement son support à VirtualBox et répéter la vérification immédiatement avant une mutation. |
| `persistence.sh` · `lab_boot_changed` | Deux boot IDs UUID, 0 s’ils sont valides et distincts | Comparaison pure et insensible à la casse. |
| `persistence.sh` · `lab_require_new_boot` | Ancien boot ID, 2 si argument absent et 3 si comparaison impossible | Lit le boot ID courant. Conserver séparément le UUID de la même VM dans le rapport. |

Charger `common.sh` avant les fonctions qui journalisent. Employer `set -euo pipefail` dans les points d’entrée. Le prévol de stockage vérifie un disque vierge et ne doit pas servir à valider un disque contenant déjà des données. Les tests de politique en runner ne mutent aucun disque et ne changent aucune route.
