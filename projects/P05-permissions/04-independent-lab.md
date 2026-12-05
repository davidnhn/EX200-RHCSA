# Partager les opérations d’exploitation

## A · Répertoire d’équipe

Créer le parent `/srv/rhcsa-collab` avec propriétaire et groupe root, en mode 0755. Sous ce parent, `team` appartient à root et au groupe `rhcsa-ops`, permet la collaboration au groupe, refuse les accès aux autres et transmet le groupe aux objets créés. Le fichier `handover.txt` appartient à l’analyste, au groupe d’exploitation, a le mode 0660 et contient une ligne non vide de passation. Démontrer lecture et écriture pour le relecteur et refus de lecture pour l’intervenant externe.

## B · Zone de dépôt

Créer `drop` sous le même parent, avec accès groupe équivalent, héritage du groupe et protection contre la suppression des entrées d’un membre par un autre. À la nouvelle connexion locale de l’analyste et du relecteur, fixer les droits de création typiques à 0660 pour les fichiers et 0770 pour les répertoires via le masque. Démontrer la persistance du mode, du masque et des refus après redémarrage.
