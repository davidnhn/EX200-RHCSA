# Recette P25

Les tests automatisés du [manifeste](../objectives.yaml) vérifient des comportements ciblés. Recueillir les preuves de fonctionnement depuis les VM avec le [protocole de validation](../../../docs/vm-validation.md). Lancer les points d’entrée de server01 en root depuis la copie revue. Les preuves de démarrage sont des lignes citées en arguments distincts et conservées localement.

```text
bash scripts/validate.sh LAB_ID ROLE UUID_DMI SCENARIO [INTERFACE MAC UUID_PROFIL [INVENTAIRE TOKEN_TIMER EPOCH TOKEN_JOURNAL]]
bash scripts/validate-after-reboot.sh PREUVE_AVANT PREUVE_APRES LAB_ID ROLE UUID_DMI SCENARIO [INTERFACE MAC UUID_PROFIL [INVENTAIRE TOKEN_TIMER EPOCH TOKEN_JOURNAL]]
```

Les résultats 0 et 1 distinguent réussite et divergence. Le code 2 signale un appel invalide, 3 une cible ou preuve refusée et 4 une observation manquante si les assertions exécutées réussissent.

## P25-M01

Observer les symptômes avant préparation, la chronologie, les transactions signées et le journal persistant, les résultats minimaux, puis la restauration.

## P25-M02

Rejouer les cas SSH et pare-feu avec les deux rôles et les deux familles de P22.

## P25-M03

Utiliser les preuves qualifiées P19 et P20 dans le challenge. Consigner NOT_TESTED si le socle n’est pas qualifié. Les marqueurs P13/P15 et les valeurs temporelles restent dans les preuves locales.
