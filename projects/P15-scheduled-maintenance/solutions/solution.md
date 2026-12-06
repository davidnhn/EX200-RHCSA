# Correction P15

Reprendre l’identifiant du marqueur dans les trois commandes. Pour autonomous, éditer la table de ex200schedule avec sudo crontab -u ex200schedule -e, en préservant les entrées existantes. Employer le service homonyme et les deux échéances monotones du sujet. Pour challenge, inspecter l’ID du témoin at avec atq et at -c, puis cibler exclusivement cet ID avec atrm. Utiliser le calendrier UTC à la seconde 45 et activer le timer durablement.

```bash
# L'analyse du calendrier ne programme aucune tâche.
systemd-analyze calendar --iterations=3 '*-*-* *:*:45 UTC'
# Comparer la prochaine échéance avec la dernière exécution du service.
systemctl list-timers --all ex200-p15-challenge.timer
sudo journalctl -b -u ex200-p15-challenge.service --no-pager
```

P15-I01. Après lecture des lignes de crond, corriger la présence du champ utilisateur, les permissions ou les chemins. Attendre la prochaine occurrence et vérifier le compte et l’heure du marqueur. P15-I02. Comparer actif, enabled et la configuration de l’unité. Activer .timer au boot, corriger le service appelé, puis observer une nouvelle fenêtre. Un at disparu se diagnostique par le journal atd et sa trace de résultat. En cleanup, désactiver le timer nommé, retirer la seule ligne cron du lab ou le fichier dédié, et annuler uniquement les identifiants at connus qui restent. Le snapshot ramène aussi le compte et les traces à l’état initial.
