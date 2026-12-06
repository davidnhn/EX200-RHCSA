# Recette P16

Les tests automatisés du [manifeste](../objectives.yaml) couvrent des comportements ciblés. Recueillir les résultats d’exploitation depuis les invités qualifiés et lier les relevés au [protocole de validation](../../../docs/vm-validation.md).

```text
sudo bash scripts/validate.sh LAB_ID UUID_DMI SCENARIO
sudo bash scripts/validate-after-reboot.sh PREUVE_AVANT PREUVE_APRES LAB_ID UUID_DMI SCENARIO
```

Les preuves de démarrage sont des lignes citées en arguments distincts et enregistrées localement. Un résultat 1 indique une assertion en échec, 2 une entrée invalide, 3 une cible ou preuve refusée et 4 une observation manquante si les assertions exécutées réussissent. Le code 0 confirme les assertions exécutées.

## P16-M01

Vérifier la zone, la disponibilité et l’adresse d’infra01, puis confronter le choix client, sa correction et l’état Leap. Reproduire la perte de sélection en repartant d’un client vierge.

## P16-M02

Capturer l’acquisition après reboot de server01, puis vérifier la reprise après une interruption indépendante d’infra01. Consigner le caractère isolé de la référence.
