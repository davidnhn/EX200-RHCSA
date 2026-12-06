# Exploiter systemctl et les unités de lab

| Besoin | Syntaxe et résultat |
| --- | --- |
| Observer une unité | systemctl status UNITÉ présente le dernier état et des lignes journald. systemctl show -p ActiveState -p SubState -p MainPID UNITÉ sort des propriétés utilisables dans un script. --value restitue la valeur de chaque propriété demandée. |
| Changer le runtime | systemctl start, stop, restart UNITÉ demandent une transaction à PID 1. reload requiert un mécanisme défini par le service. Après stop, relever inactive et l’échec de la sonde pair. |
| Commander l’installation | systemctl enable UNITÉ crée les liens, disable les enlève. --now ajoute l’action runtime correspondante. is-enabled teste les liens et affiche notamment enabled, disabled ou static. |
| Vérifier le verdict | systemctl is-active --quiet UNITÉ et is-failed --quiet UNITÉ se testent par code. is-failed retourne 0 quand l’échec est constaté. Observer aussi le service rendu. |
| Consulter les définitions | systemctl cat UNITÉ rend le fichier et les drop-ins. systemctl edit UNITÉ ouvre une surcharge administrateur. daemon-reload charge les modifications. |
| Inventaire | systemctl list-units --type=service --all expose les unités chargées. systemctl list-unit-files --type=service décrit les définitions et leurs états d’installation. |
| Avant puis après une panne | systemd-analyze verify FICHIER vérifie la définition et peut signaler une commande absente. journalctl -b -u UNITÉ sépare les événements du boot courant. systemctl reset-failed UNITÉ efface le résultat d’échec et le compteur de redémarrages de cette unité. |
| Observer le réseau | ss -ltn montre les sockets TCP en écoute sans résolution. curl --noproxy '*' --fail --max-time 4 URL désactive le proxy, signale les erreurs HTTP et borne l’attente. Utiliser l’adresse et le port de l’instance assignée. |

Consulter man systemctl, systemd.unit, systemd.service, systemd.exec, systemd-analyze et journalctl dans l’invité. Réserver les mutations à l’instance EX200 attribuée.
