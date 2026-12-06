# Recette P14

Les tests automatisés du [manifeste](../objectives.yaml) couvrent des comportements ciblés. Recueillir les résultats d’exploitation depuis les invités qualifiés et lier les relevés au [protocole de validation](../../../docs/vm-validation.md).

```text
sudo bash scripts/validate.sh LAB_ID UUID_DMI SCENARIO
sudo bash scripts/validate-after-reboot.sh PREUVE_AVANT PREUVE_APRES LAB_ID UUID_DMI SCENARIO
```

Les preuves de démarrage sont des lignes citées en arguments distincts et enregistrées localement. Un résultat 1 indique une assertion en échec, 2 une entrée invalide, 3 une cible ou preuve refusée et 4 une observation manquante si les assertions exécutées réussissent. Le code 0 confirme les assertions exécutées.

## P14-M01

Attester en console l’arrêt ordonné, la cible ponctuelle avec la ligne noyau et les conditions de retour au mode nominal. Observer le VDI, le montage et l’ouverture de session du compte fictif rétabli sans exposer de secrets.

## P14-M02

Capturer le défaut, l’entrée BLS, le noyau actif, l’argument et l’état SELinux après le boot normal. Vérifier la restauration du snapshot.
