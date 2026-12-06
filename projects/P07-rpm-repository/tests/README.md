# Recette P07

Les cas automatisés sont identifiés dans le [manifeste](../objectives.yaml). Appliquer le [protocole de validation](../../../docs/vm-validation.md) sur RHEL 10 à part.

## P07-M01

Séparer quatre observations. `repoquery` identifie une offre dans la métadonnée. Un plan montre la résolution et ses dépendances. Le code de DNF, son historique et l’inventaire RPM avant/après démontrent la transaction. Le contrôle `rpm -V` et la lecture du témoin livrent une preuve de l’effet sur le contenu pédagogique. Sur un logiciel exécutable, ajouter une vérification de son comportement réel sous le compte visé.

## P07-M02

Qualifier séparément le DVD, le fichier local, le dépôt HTTP et l’atelier CDN avec droits Red Hat. Dans un installroot neuf, garder les versions et témoins avant/après installation, mise à jour et suppression. Chaque action utilise un cache propre à la recette. Repartir d’un autre installroot vierge pour démontrer que l’absence d’une dépendance échoue sans laisser de paquet partiel. Après reboot, relire la version et les sections en place. [Recette installroot](../../../infrastructure/repositories/README.md)
