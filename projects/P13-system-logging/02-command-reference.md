# Rechercher par boot, unité et période

| Besoin | Syntaxe et résultat |
| --- | --- |
| Inventaire | journalctl --list-boots affiche index relatif, identifiant et bornes temporelles des boots disponibles. journalctl -b vise le courant. -b -1 désigne le précédent connu. Pour une preuve, utiliser -b ID. |
| Unité ou noyau | journalctl -u UNITÉ -b filtre le boot et l’unité. journalctl -k -b lit les entrées noyau de ce boot. dmesg --level=err,warn inspecte le tampon accessible de la session système. |
| Priorité | journalctl -p warning -b accepte warning et les sévérités supérieures. PRIORITY=4 exige une égalité. Des filtres de champs différents sont cumulés. |
| Temps | journalctl --since '2026-12-06 09:00:00' --until '2026-12-06 09:05:00' limite la plage locale. --utc normalise l’affichage. -o short-iso-precise donne des dates ISO précises. |
| Suivi | journalctl -f -u UNITÉ suit les événements au fil de l’eau. Arrêter avec Ctrl-C. -n 25 borne la première lecture. --no-pager convient aux preuves. |
| Injecter un témoin | logger -p user.notice -t ex200-p13 -- 'Témoin' envoie un événement syslog. -p fixe facilité et priorité, -t fixe le tag. systemd-run --unit=UNITÉ lance un processus transitoire dont les écritures peuvent être corrélées à _SYSTEMD_UNIT. |
| Stockage | journalctl --disk-usage lit l’espace utilisé. --flush demande le transfert préparé par la configuration. --rotate ferme les fichiers actifs et ouvre une nouvelle génération. Réserver les opérations de rotation à la VM d’exercice, car la rétention peut éliminer des journaux plus anciens. |
| Format | journalctl -o json rend un objet JSON par ligne. Lire les accès et ne collecter que les champs utiles. |

Pages locales · man journalctl, journald.conf, systemd-journald.service, systemd-run, logger, dmesg et rsyslog.conf.
