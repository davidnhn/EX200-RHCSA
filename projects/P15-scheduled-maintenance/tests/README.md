# Recette P15

Les tests automatisés du [manifeste](../objectives.yaml) couvrent des comportements ciblés. Recueillir les résultats d’exploitation depuis les invités qualifiés et lier les relevés au [protocole de validation](../../../docs/vm-validation.md).

```text
sudo bash scripts/validate.sh LAB_ID UUID_DMI SCENARIO MARQUEUR EPOCH_DEBUT
sudo bash scripts/validate-after-reboot.sh PREUVE_AVANT PREUVE_APRES LAB_ID UUID_DMI SCENARIO MARQUEUR EPOCH_DEBUT_COURANT
```

Les preuves de démarrage sont des lignes citées en arguments distincts et enregistrées localement. Un résultat 1 indique une assertion en échec, 2 une entrée invalide, 3 une cible ou preuve refusée et 4 une observation manquante si les assertions exécutées réussissent. Le code 0 confirme les assertions exécutées.

## P15-M01

Consigner atq avant et après le job, le journal et l’ID retiré s’il y a lieu, puis croiser toutes les traces avec leurs lanceurs respectifs.

## P15-M02

Observer de nouvelles occurrences cron et timer après reboot. Pour le jeu calendaire, planifier une échéance manquée et observer le rattrapage.
