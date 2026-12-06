# Journaux et chronologie de démarrage

systemd-journald reçoit stdout/stderr des services, les messages natifs du journal, les flux syslog et des événements du noyau. Il associe notamment _BOOT_ID, _SYSTEMD_UNIT, _PID, PRIORITY et des horodatages. Les champs préfixés par _ sont attachés par le journal à la source. Une recherche de texte n’équivaut pas à une corrélation fiable par unité et identifiant de boot.

Le journal volatile vit sous /run/log/journal. /var/log/journal conserve les fichiers par machine lorsque Storage=persistent est disponible. Storage=auto choisit le stockage persistant notamment si le répertoire existe, et volatile impose /run. Le début de boot peut d’abord journaliser en mémoire. journalctl --flush bascule et copie les entrées volatiles vers le stockage persistant lorsqu’il est disponible. Voir systemd-journal-flush.service. L’existence du répertoire peut refléter un état ancien. La preuve attendue retrouve un événement réellement émis au boot antérieur depuis un boot distinct. Le réglage se lit avec systemd-analyze cat-config systemd/journald.conf et la rétention dépend aussi de l’espace, du volume et de la rotation.

| Priorité | Signification syslog |
| --- | --- |
| 0–2 | emergency, alert, critical |
| 3–4 | error, warning |
| 5–6 | notice, info |
| 7 | debug |

Un seuil journalctl -p warning inclut les priorités plus sévères, dont error. L’égalité PRIORITY=4 est plus sélective. rsyslog peut router certains messages vers des fichiers, tels que /var/log/messages, lorsqu’il est installé et configuré pour le faire. Sa rotation et sa politique sont indépendantes de journald. Le tampon noyau est également visible avec dmesg selon les droits et n’a pas la même rétention que le journal filtré. L’horodatage monotone est relatif au boot. Le temps civil facilite les corrélations entre VM mais peut changer lors d’une synchronisation horaire. Documenter le fuseau et la fenêtre.
