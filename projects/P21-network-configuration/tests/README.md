# Recette P21

Les tests automatisés du [manifeste](../objectives.yaml) vérifient des comportements ciblés. Recueillir les preuves de fonctionnement depuis les VM avec le [protocole de validation](../../../docs/vm-validation.md). Lancer les points d’entrée de server01 en root depuis la copie revue. Les preuves de démarrage sont des lignes citées en arguments distincts et conservées localement.

```text
bash scripts/validate.sh LAB_ID ROLE UUID_DMI SCENARIO [INTERFACE MAC UUID_PROFIL]
bash scripts/validate-after-reboot.sh PREUVE_AVANT PREUVE_APRES LAB_ID ROLE UUID_DMI SCENARIO [INTERFACE MAC UUID_PROFIL]
```

Les résultats 0 et 1 distinguent réussite et divergence. Le code 2 signale un appel invalide, 3 une cible ou preuve refusée et 4 une observation manquante si les assertions exécutées réussissent.

## P21-M01

Contrôler le raccordement des trois rôles et les deux réponses DNS. Observer le nom par NSS et une tentative négative masquée par /etc/hosts.

## P21-M02

Attester les adresses et UUID après reboot. Depuis server02, vérifier la bannière du service après reboot de server01 avant toute activation manuelle.
