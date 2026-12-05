# Identité, authentification et délégation

Le noyau manipule UID et GID. NSS résout des noms depuis les fichiers locaux ou d’autres sources. `/etc/passwd` contient UID, GID principal, home et shell. `/etc/shadow` conserve le verifier de mot de passe et les champs d’échéance. `/etc/group` contient GID et adhésions secondaires explicites, tandis que `/etc/gshadow` conserve les données restreintes sur les groupes. Une session acquiert ses groupes lors de son ouverture. Lire les groupes de l’utilisateur connu de NSS ne met pas à jour un processus déjà lancé.

L’expiration du mot de passe, son verrouillage et l’expiration du compte sont des attributs différents. PAM compose les décisions de session. Un service exécuté sous un compte dédié peut fonctionner sans shell interactif ni mot de passe utilisable.

`su -` crée un environnement de connexion cible. `sudo` évalue selon utilisateur, hôte, identité cible, chemin et arguments autorisés. Vérifier une règle avec le parseur sudoers et sous l’identité déléguée. La cible `multi-user.target` permet au service de session et aux opérateurs de fonctionner sans environnement graphique.
