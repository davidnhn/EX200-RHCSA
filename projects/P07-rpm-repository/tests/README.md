# Recette P07

Les cas automatisés sont identifiés dans le [manifeste](../objectives.yaml). Appliquer le [protocole de validation](../../../docs/vm-validation.md) sur RHEL 10 à part.

## P07-M01

Observer la résolution unique et l’historique de la transaction. Garder les sorties du plan, le dépôt, le nom, l’EVR et le résultat. Un repoquery démontre un candidat, aucun historique de provenance.

## P07-M02

Qualifier séparément le DVD, le fichier local, le dépôt HTTP et l’atelier CDN avec droits Red Hat. Produire deux transactions dans un installroot neuf et un témoin dépendance absente sur un autre installroot. Après reboot, relire la version et les sections en place.
