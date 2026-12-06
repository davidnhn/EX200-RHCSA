# Incidents de planification

## P15-I01

La table crontab existe mais aucune marque ne se crée. Le scénario peut mélanger les formats utilisateur et système ou utiliser un chemin relatif dans un environnement réduit. Lire l’identité d’exécution, la syntaxe et le journal crond.

## P15-I02

Le timer était visible dans list-timers avant l’arrêt, mais aucun déclenchement ne revient après reboot. Observer is-enabled et les calendriers, puis lire le journal du service. Retrouver aussi l’ID initial de la tâche at si sa trace manque malgré une file vide.
