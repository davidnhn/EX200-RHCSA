# Fenêtre de maintenance répétable

## P15-G01

Dans server01 et sous snapshot identifié, vérifier la disponibilité de atd et crond et l’horloge. Préparer un compte système dédié ex200schedule sans connexion interactive, avec son groupe homonyme. Confirmer que le nom est libre ou correspond déjà exactement au compte du lab. Installer scripts/mark.sh en root, mode 0755, sous /usr/local/libexec/ex200-p15-mark.sh. Créer /var/lib/ex200-p15 avec propriétaire root et mode 0755, puis son sous-répertoire guided en 0750 avec propriétaire ex200schedule:ex200schedule. Vérifier les contextes avec restorecon. Activer les deux démons au démarrage avant les tests. Choisir une période où l’horloge de l’invité est stable pour mesurer la fenêtre.

```bash
token=$(od -An -N8 -tx1 /dev/urandom | tr -d ' \n')
# Installer d'abord la programmation avec la même valeur de token partout.
lower=$(date +%s)
# La commande soumise contient uniquement des chemins fixes et un marqueur hexadécimal.
printf '/usr/bin/bash /usr/local/libexec/ex200-p15-mark.sh guided at %s\n' "$token" |
    sudo -u ex200schedule at now + 2 minutes
sudo -u ex200schedule atq
```

Avant la consommation, relever l’ID retourné et exécuter `sudo bash scripts/observe-at.sh "$lab_id" "$dmi" guided "$token" "$job_id"`. Le script compare le contenu de la commande et la présence du travail dans la file. Garder ce relevé privé et le rapprocher du journal d’atd sur le même boot.

Utiliser le modèle [cron](configs/cron.example) comme /etc/cron.d/ex200-p15-guided. Dans les modèles [service](configs/job.service.example) et [timer](configs/job.timer.example), remplacer le marqueur d’exemple et employer le nom ex200-p15-guided pour les deux fichiers. Type=oneshot fait attendre la fin du script. User/Group et ReadWritePaths bornent l’identité et la destination. OnCalendar calcule une échéance UTC à la seconde 20 de chaque minute. AccuracySec=1s borne la fenêtre d’agrégation. Unit précise le service, Persistent rattrape un déclenchement calendaire manqué, WantedBy=timers.target fixe le lien de persistance. Vérifier et activer le timer après daemon-reload.

Attendre la disparition de l’ID dans atq et deux occurrences distinctes de chaque travail récurrent. Dans les six minutes suivant lower, passer au validateur lab, DMI, scénario, token et lower. Démontrer les traces des trois lanceurs dans leurs journaux. Faire un vrai reboot, relever une nouvelle borne dans le boot courant, puis vérifier deux nouvelles occurrences pour cron et le timer. La tâche at déjà consommée ne doit pas revenir. Pour tester Persistent, arrêter la VM pendant au moins une échéance et rapprocher la première activation après démarrage de l’échéance manquée.
