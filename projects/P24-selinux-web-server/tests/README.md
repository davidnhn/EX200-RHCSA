# Recette P24

Les tests automatisés du [manifeste](../objectives.yaml) vérifient des comportements ciblés. Recueillir les preuves de fonctionnement depuis les VM avec le [protocole de validation](../../../docs/vm-validation.md). Lancer les points d’entrée de server01 en root depuis la copie revue. Les preuves de démarrage sont des lignes citées en arguments distincts et conservées localement.

```text
bash scripts/validate.sh LAB_ID ROLE UUID_DMI SCENARIO
bash scripts/validate-after-reboot.sh PREUVE_AVANT PREUVE_APRES LAB_ID ROLE UUID_DMI SCENARIO
```

Les résultats 0 et 1 distinguent réussite et divergence. Le code 2 signale un appel invalide, 3 une cible ou preuve refusée et 4 une observation manquante si les assertions exécutées réussissent.

## P24-M01

Vérifier les ports déjà associés, le domaine réel, l’erreur de bind et le retour des réponses après la correction. Relever les AVC nommés du relais et du fichier à conserver refusé.

## P24-M02

Comparer la valeur du booléen avant et après correction. Produire les réponses des deux familles et le refus du fichier dédié au boot suivant.
