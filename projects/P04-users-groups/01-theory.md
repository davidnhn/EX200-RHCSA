# Identité, authentification et délégation

Le noyau manipule UID et GID. NSS résout des noms depuis les fichiers locaux ou d’autres sources. `/etc/passwd` contient UID, GID principal, home et shell. `/etc/shadow` conserve le verifier de mot de passe et les champs d’échéance. `/etc/group` contient GID et adhésions secondaires explicites, tandis que `/etc/gshadow` conserve les données restreintes sur les groupes. Une session acquiert ses groupes lors de son ouverture. Lire les groupes de l’utilisateur connu de NSS ne met pas à jour un processus déjà lancé.

L’expiration du mot de passe, son verrouillage et l’expiration du compte sont des attributs différents. PAM compose les décisions de session. Un service exécuté sous un compte dédié peut fonctionner sans shell interactif ni mot de passe utilisable.

`su -` crée un environnement de connexion cible. `sudo` évalue selon utilisateur, hôte, identité cible, chemin et arguments autorisés. Vérifier une règle avec le parseur sudoers et sous l’identité déléguée. La cible `multi-user.target` permet au service de session et aux opérateurs de fonctionner sans environnement graphique.

## NSS et PAM interviennent à des étapes différentes

NSS répond aux questions de résolution : quel UID correspond à ce nom, quel GID primaire figure dans passwd et quels groupes une session doit recevoir. Ses sources sont ordonnées dans `/etc/nsswitch.conf`. `getent -s files` vérifie un enregistrement local. `id NOM` peut consulter une autre source si elle est active. Dans un processus déjà lancé, `id` montre les identités de la session. Le noyau utilise les identifiants effectifs pour la plupart des décisions d’accès, avec notamment le fsuid pour les fichiers sous Linux. Les identifiants réels sont utiles pour établir l’origine du processus. `id -ru` distingue l’UID réel et `id -u` l’UID effectif.

PAM compose des étapes d’authentification, de contrôle de compte, de gestion de secrets et d’ouverture de session. Une clé ou un mot de passe valide peut coexister avec un compte qui a expiré. Shadow stocke les dates en jours depuis l’époque Unix, de même que les compteurs d’âge. Le maximum date l’expiration du mot de passe. L’inactivité peut interdire la connexion après cette expiration. L’échéance du compte est une date indépendante. La preuve utile relève les dates et les états, en laissant les verifiers de mot de passe dans shadow.

La politique sudo est appliquée après identification du compte et de ses groupes. Elle peut agréger plusieurs sources. Un fragment sur disque et une sonde qui réussit ne suffisent pas à exclure des privilèges supplémentaires. Examiner la liste effective et tester la délégation la plus étroite sous le compte cible.
