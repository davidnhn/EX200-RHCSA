# Placer une tâche et constater son exécution

| Interface | Commandes utiles et vérification |
| --- | --- |
| atd | systemctl is-active atd.service vérifie le démon. Donner une commande à at now + 2 minutes depuis l’identité dédiée. Le délai s’applique à l’horloge de l’invité. Relever le numéro rendu avant l’exécution. |
| File at | atq liste les travaux planifiés. at -c ID affiche le contenu, qui peut inclure l’environnement. Garder la sortie privée. atrm ID retire uniquement le numéro dont l’identité et le contenu concordent. |
| Table utilisateur | crontab -e édite la table du compte courant, -l la lit, -r supprime toute cette table. Pour un seul travail, éditer la ligne dédiée. Sous root, -u COMPTE porte sur la table de l’identité précisée. |
| Table système | Installer un fichier root:root et 0644 sous /etc/cron.d/ avec une fin de ligne et l’utilisateur explicite. Contrôler la relecture et journalctl -u crond. Appliquer le calendrier et le PATH voulus dans ce fichier. |
| Calendrier systemd | systemd-analyze calendar --iterations=4 '…' fixe le nombre de prochaines occurrences affichées. Vérifier leur fuseau et la date réelle. systemctl list-timers --all affiche les timers chargés, prochaine et dernière échéances. |
| Activer une paire | Placer .timer et .service sous /etc/systemd/system, vérifier avec systemd-analyze verify, puis sudo systemctl daemon-reload. sudo systemctl enable --now NOM.timer installe le lien et active le timer maintenant. Contrôler séparément le service appelé. |
| Observer une occurrence | journalctl -b -u NOM.service et systemctl show -p Result NOM.service donnent le résultat du service. Confronter au contenu et au boot ID du marqueur, avant et après le reboot. |

Pages locales · man at, atd, crontab (sections 1 et 5), crond, systemd.timer, systemd.time et journalctl.
