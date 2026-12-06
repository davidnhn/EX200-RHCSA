# Fenêtre de maintenance du matin

## P14-E01

Jeu autonomous. Le service doit revenir après un arrêt complet et un allumage depuis VirtualBox. Établir la preuve de l’arrêt normal, du boot distinct et de la console disponible.

## P14-E02

Démarrer une fois en emergency.target depuis l’entrée GRUB autorisée. Décrire ce que montre findmnt sur la racine et retrouver le mode multi-utilisateur au démarrage suivant. Le défaut doit rester inchangé.

## P14-E03

Sur le clone, rétablir l’accès d’un compte administrateur de test via le média de secours. Démontrer une session locale normale et SELinux enforcing après récupération. Restaurer le clone.

## P14-E04

Appliquer un défaut durable multi-user.target et prouver qu’il est atteint lors d’un boot sans surcharge.

## P14-E05

Depuis un snapshot séparé, ajouter loglevel=5 à l’entrée par défaut. Vérifier que le changement ne vise qu’une entrée, puis rapporter le noyau, l’argument actif et l’état après retour arrière.
