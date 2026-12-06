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

Relever `rpm -q chrony` et les sorties réellement produites par `LC_ALL=C chronyc -n -c sources` et `LC_ALL=C chronyc -n -c tracking`. Conserver une capture pour acquisition, une après perte de la source (Reach et ancienneté peuvent décroître progressivement) et une après reprise. Rejouer chaque capture en entrée de `scripts/chrony-match.py source IP` et `scripts/chrony-match.py tracking`, puis justifier le résultat en lisant les sorties humaines de la même version. Le parseur doit refuser une source non sélectionnée ou trop ancienne, et accepter la source prévue une fois réacquise. La référence locale de stratum 10 atteste un accord avec infra01. Une preuve UTC exige une référence externe qualifiée.
