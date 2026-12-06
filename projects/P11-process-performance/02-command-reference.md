# Observer avant de modifier

| Commande | Lecture, effet et diagnostic |
| --- | --- |
| ps -p "$pid" -o pid,ppid,stat,ni,pcpu,rss,vsz,args | -p désigne un PID. -o fixe les colonnes. RSS et VSZ sont en Kio. STAT peut inclure des suffixes comme + pour le groupe au premier plan. Ajouter -L pour les threads et lwp à la liste. |
| pstree -p "$pid", top -p "$pid" | pstree rend l’arborescence et -p imprime les PID. top rafraîchit les mesures du PID sélectionné. top -H distingue les threads, q quitte la surveillance. |
| pgrep -a -u "$uid" -x NOM, pidof NOM | -x impose le nom entier et -a imprime la commande avec le PID. Le nom comm peut être tronqué. pidof rassemble les PID par programme. Ces recherches servent à observer. |
| jobs -l, fg %1, bg %1 | -l ajoute les PID. %1 est un numéro de job dans le shell courant. Vérifier le numéro juste avant fg/bg. Sans contrôle de tâche interactif, leur comportement diffère. |
| kill -TERM "$pid", pkill -x NOM | kill traite le signal et le PID donné. pkill adresse chaque résultat de la recherche et peut toucher plusieurs tâches. Pour l’exercice, utiliser le lanceur ciblé par pidfd pour tous les signaux. |
| nice -n 7 COMMANDE, renice -n 7 -p "$pid" | nice ajoute un incrément au NI hérité. Avec renice de util-linux, -n et -p fixent ici la valeur du PID. Confirmer le résultat immédiat avec ps. Utiliser uniquement le PID du job possédé et vérifié. |
| free -m, uptime, vmstat 1 4 | free convertit les valeurs en Mio. uptime donne les trois moyennes de charge. vmstat échantillonne une fois par seconde quatre fois. Sa première ligne de données peut agréger depuis le boot. Regarder r, b, si, so, us, sy et wa. |
| tuned-adm list, active, recommend | list montre les profils installés. active montre celui chargé. recommend choisit d’après le matériel et la VM. Consigner les trois sorties avant de choisir. |
| sudo tuned-adm profile NOM, sudo tuned-adm verify | profile charge le réglage choisi. verify confronte les réglages attendus au noyau courant et peut signaler une dérive. Relever systemctl is-enabled tuned.service puis vérifier après reboot. |

Pages locales de référence · man ps, pstree, top, pgrep, pidof, signal, nice, renice, free, vmstat et tuned-adm. Les noms de colonnes disponibles se consultent aussi avec ps L.
