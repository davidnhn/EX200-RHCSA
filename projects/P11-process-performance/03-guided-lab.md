# Maintenance de capacité

## P11-G01

Dans server01 qualifié, prendre un snapshot et ouvrir une session ordinaire. Le jeu guided utilise une charge CPU intermittente et une allocation de 8 Mio. Le superviseur lance un seul enfant pendant 90 secondes au plus, avec coupe-circuit si l’enfant est suspendu. Les projets sont à réaliser un à la fois.

Configurer TuneD avant de lancer les charges courtes. Relever le profil initial, utiliser tuned-adm list puis, depuis la console identifiée avec sudo, activer tuned.service au boot et sélectionner balanced. Contrôler active et verify.

```bash
# Les 16 chiffres hexadécimaux identifient cette séance, pas un secret.
token=$(od -An -N8 -tx1 /dev/urandom | tr -d ' \n')
bash scripts/workload.sh "$lab_id" "$dmi" run guided cpu "$token" &
jobs -l
# Le lanceur écrit PID, tick et marqueur de son enfant.
ps -p "$pid" -o pid,ppid,stat,ni,pcpu,rss,vsz,args
# inspect confirme les arguments et l'identité. Le renice reste sans sudo.
bash scripts/workload.sh "$lab_id" "$dmi" inspect guided cpu "$token" "$pid" "$tick"
renice -n 7 -p "$pid"
ps -p "$pid" -o stat,ni,pcpu,rss
```

Affecter pid et tick aux deux valeurs du lanceur avant les lectures. Observer `top -p "$pid"` et quitter avec q. Avec les arguments du lanceur, appeler STOP puis CONT à la place de inspect et comparer STAT. Avant d’envoyer TERM, passer au validateur le tuple du worker CPU vivant et vérifier P11-A01. Un essai avec un tick erroné doit refuser le signal. Envoyer ensuite TERM au worker par son pidfd et relever le diagnostic du superviseur et la disparition de /proc pour l’instance suivie. Refaire la mesure avec memory et comparer RSS.

Rejouer TuneD après reboot. Restaurer le profil initial ou le snapshot lorsque la séance se termine.

Pour pratiquer directement les commandes EX200 en session ordinaire, lancer `nice -n 5 sleep 45`, suspendre ce job avec Ctrl-Z, puis observer `jobs -l`, reprendre avec `bg %N` et ramener au premier plan avec `fg %N` (N provient de la liste de ce shell). Ressuspendre si besoin, reprendre en arrière-plan, relever le seul PID du job possédé avec ps, augmenter NI avec renice, vérifier dans ps et top, puis utiliser le builtin `kill -TERM %N` sur ce job identifié dans le shell courant. Le lanceur du lab sert à sécuriser les charges et leurs mesures. Les commandes à pratiquer sans lui sont ps, top, nice, renice, jobs, bg, fg et kill.
