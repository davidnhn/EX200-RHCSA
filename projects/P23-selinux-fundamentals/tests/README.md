# Recette P23

Les tests automatisés du [manifeste](../objectives.yaml) vérifient des comportements ciblés. Recueillir les preuves de fonctionnement depuis les VM avec le [protocole de validation](../../../docs/vm-validation.md). Lancer les points d’entrée de server01 en root depuis la copie revue. Les preuves de démarrage sont des lignes citées en arguments distincts et conservées localement.

```text
bash scripts/validate.sh LAB_ID UUID_DMI SCENARIO [--denied BOOT_ID EPOCH_DEBUT]
bash scripts/validate-after-reboot.sh PREUVE_AVANT PREUVE_APRES LAB_ID UUID_DMI SCENARIO
```

Les résultats 0 et 1 distinguent réussite et divergence. Le code 2 signale un appel invalide, 3 une cible ou preuve refusée et 4 une observation manquante si les assertions exécutées réussissent.

## P23-M01

Observer l’aller et le retour contrôlés du mode. Garder lien console, chronologie et AVC en enforcing autour du refus. Capturer la propriété réelle du fichier et le domaine de son processus.

## P23-M02

Confirmer les étiquettes restaurées et une vraie lecture après reboot en enforcing. Vérifier la règle locale du jeu challenge.
