# Recette P12

Les tests automatisés du [manifeste](../objectives.yaml) couvrent des comportements ciblés. Recueillir les résultats d’exploitation depuis les invités qualifiés et lier les relevés au [protocole de validation](../../../docs/vm-validation.md).

```text
sudo bash scripts/validate.sh LAB_ID ROLE UUID_DMI SCENARIO [--stopped]
sudo bash scripts/validate-after-reboot.sh PREUVE_AVANT PREUVE_APRES LAB_ID ROLE UUID_DMI SCENARIO
```

Les preuves de démarrage sont des lignes citées en arguments distincts et enregistrées localement. Un résultat 1 indique une assertion en échec, 2 une entrée invalide, 3 une cible ou preuve refusée et 4 une observation manquante si les assertions exécutées réussissent. Le code 0 confirme les assertions exécutées.

## P12-M01

Relever état, réponse HTTP et refus après stop sur les deux rôles. Capturer l’écoute et les AVC éventuels.

## P12-M02

Redémarrer server01, capturer ses deux tuples et rejouer le point d’entrée post-reboot. Relancer la sonde depuis server02 après le reboot du serveur, puis après son propre reboot pour qualifier les deux rôles.
