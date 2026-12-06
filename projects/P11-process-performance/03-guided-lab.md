# Maintenance de capacité

## P11-G01

Dans server01 qualifié, prendre un snapshot et ouvrir une session ordinaire. Le jeu guided utilise une charge CPU intermittente et une allocation de 8 Mio. Le superviseur lance un seul enfant pendant 90 secondes au plus, avec coupe-circuit si l’enfant est suspendu. Les projets sont à réaliser un à la fois.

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

Affecter pid et tick aux deux valeurs du lanceur avant les lectures. Avec les mêmes arguments, appeler STOP puis CONT à la place de inspect et comparer STAT. Envoyer TERM au worker et relever le diagnostic du superviseur et la disparition de /proc pour l’instance suivie. Un essai avec un tick erroné doit refuser le signal. Refaire la mesure avec memory et comparer RSS. Utiliser aussi un job interactif de type sleep 45 pour expérimenter Ctrl-Z, bg et fg dans ce seul shell. Attendre la fin de ce job.

Relever le profil initial. Depuis la console identifiée avec sudo, vérifier tuned-adm list, puis activer tuned.service au boot et sélectionner balanced. Contrôler active et verify. Avant d’arrêter le worker CPU, exécuter le validateur avec les arguments de priorité. Rejouer la partie TuneD après reboot. Restaurer le profil initial ou le snapshot lorsque la séance se termine.
