# Recette P22

Les tests automatisés du [manifeste](../objectives.yaml) vérifient des comportements ciblés. Recueillir les preuves de fonctionnement depuis les VM avec le [protocole de validation](../../../docs/vm-validation.md). Lancer les points d’entrée de server01 en root depuis la copie revue. Sur les pairs, lancer le validateur et la recette post-reboot avec le compte ordinaire qui détient les clés de séance.

```text
bash scripts/validate.sh LAB_ID ROLE UUID_DMI SCENARIO [INTERFACE UUID_PROFIL|KNOWN_HOSTS EMPREINTE CLE CLE_TEMOIN]
bash scripts/validate-after-reboot.sh PREUVE_AVANT PREUVE_APRES LAB_ID ROLE UUID_DMI SCENARIO [INTERFACE UUID_PROFIL|KNOWN_HOSTS EMPREINTE CLE CLE_TEMOIN]
```

Les résultats 0 et 1 distinguent réussite et divergence. Le code 2 signale un appel invalide, 3 une cible ou preuve refusée et 4 une observation manquante si les assertions exécutées réussissent.

## P22-M01

Vérifier les routes et sources des deux rôles, la disponibilité, les règles effectives dans les deux états et le résultat simultané des deux familles. Le timeout du pair refusé est un élément de preuve à corréler.

## P22-M02

Relever le pin indépendant, affirmation du compte et UID, la clé correcte et le refus témoin. Rejouer depuis les vrais pairs après reboot de server01.
