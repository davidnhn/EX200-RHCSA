# Réduire la concurrence en arrière-plan

## P11-E01

Jeu autonomous sur un snapshot propre. Le lot de traitement CPU doit continuer avec NI 11. Une charge mémoire de 12 Mio appartient à un lot devenu inutile. Identifier les workers par UID, arguments et tick, mesurer CPU/RSS sur plusieurs échantillons, suspendre puis reprendre le premier et arrêter uniquement le second. Conserver un worker témoin et son PID pour confirmer l’absence d’effet de bord. Définir virtual-guest et rendre TuneD actif après un redémarrage normal. Conserver les sorties avant, pendant et après.
