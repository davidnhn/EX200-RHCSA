# Recette P11

Les tests automatisés du [manifeste](../objectives.yaml) couvrent des comportements ciblés. Recueillir les résultats d’exploitation depuis les invités qualifiés et lier les relevés au [protocole de validation](../../../docs/vm-validation.md).

```text
sudo bash scripts/validate.sh LAB_ID UUID_DMI SCENARIO [COMPTE PID TICK MARQUEUR]
sudo bash scripts/validate-after-reboot.sh PREUVE_AVANT PREUVE_APRES LAB_ID UUID_DMI SCENARIO
```

Les preuves de démarrage sont des lignes citées en arguments distincts et enregistrées localement. Un résultat 1 indique une assertion en échec, 2 une entrée invalide, 3 une cible ou preuve refusée et 4 une observation manquante si les assertions exécutées réussissent. Le code 0 confirme les assertions exécutées.

## P11-M01

Prouver les observations avant/après charge, l’arrêt par pidfd et le témoin intact. Relever les états après STOP et CONT et le refus d’un tick divergent.

## P11-M02

Capturer profil d’origine, profil choisi, verify et deux preuves d’identité avec boot ID distinct.
