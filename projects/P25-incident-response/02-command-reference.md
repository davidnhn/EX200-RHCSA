# Registre de diagnostic

| Symptôme | Examiner en priorité | Preuve |
| --- | --- | --- |
| Connectivité | nmcli connection show --active, ip route, ip -6 route, ip neigh | Rôle, interface et source réels reliés au pair. |
| Nom discordant | getent ahosts, dig @SERVEUR NOM A/AAAA | NSS et DNS direct confrontés avec la provenance. |
| Système et compte | systemctl show -p ActiveState -p MainPID, id, stat, journalctl -b -u UNITÉ | Statut, processus, identité et réponse depuis une autre VM. |
| SSH et filtrage | ssh -v avec clé et pin dédiés, sshd -T, firewall-cmd --list-all | Comparer connexion autorisée, échec de clé et absence de connexion dans les deux familles. |
| Apache | httpd -t, ss -ltnp, getenforce, ls -Z, semanage port -l, ausearch | Comparer la requête, le type de port, le domaine, la politique et l’AVC. |
| Stockage | lsblk -b, findmnt --mountpoint, swapon --show, sha256sum | Vérifier le média, l’UUID, le montage effectif et le témoin. |
| Logiciels | rpm -q, rpm -V, dnf repolist et dnf history | Confirmer version, état du dépôt et transaction. |
| Planification et persistance | atq, crontab -l, systemctl list-timers, journalctl -b -1 | Comparer déclaration, occurrence, nouveau boot et événement antérieur. |
| NFS | nfsstat -m, findmnt, exportfs -v côté serveur | Lire le bon export et confronter les droits et la durée de montage. |

**EX200.** Réutiliser les contrôles concrets des projets. **Compléments.** Tenir une chronologie, séparer hypothèse et preuve et communiquer les limites du verdict.
