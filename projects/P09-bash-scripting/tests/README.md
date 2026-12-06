# Recette P09

`bash scripts/validate.sh NOM_WORKSPACE --seed 57291` rejoue deux cas indépendants avec seuils, ordre, doublons, champs et erreurs reproductibles. Choisir une graine de séance différente du défaut pour éprouver un traitement général. Les scripts sont lancés dans un compte ordinaire de test. [Limites du lanceur](../../../tests/README.md)

Les cas automatisés sont identifiés dans le [manifeste](../objectives.yaml). Appliquer le [protocole de validation](../../../docs/vm-validation.md) sur RHEL 10 à part.

## P09-M01

Observer le raisonnement sur les expansions et la lecture de la dernière ligne. Les assertions exécutent uniquement le script livré. ShellCheck et shfmt couvrent les corrigés suivis. La logique ne dépend pas d’un reboot.
