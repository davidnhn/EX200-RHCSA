# Maintenance de l’atelier

## P15-E01

Jeu autonomous sur snapshot propre. Programmer une tâche at sous ex200schedule, une ligne dans sa crontab utilisateur (sans champ utilisateur), et un timer monotone ex200-p15-autonomous.timer avec OnBootSec=20s puis OnUnitActiveSec=45s. Chaque action doit employer le marqueur propre à cette séance et les fichiers de ce jeu. Le timer et la crontab doivent produire de nouvelles traces après reboot. Expliquer pourquoi Persistent ne rattrape pas une échéance monotone.
