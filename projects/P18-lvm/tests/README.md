# Recette P18

Les tests automatisés du [manifeste](../objectives.yaml) utilisent des entrées contrôlées. La recette de l’invité suit le [protocole de validation](../../../docs/vm-validation.md). Citations distinctes pour toutes les preuves de boot dans la commande.

```text
sudo bash scripts/validate.sh LAB_ID UUID_DMI SCENARIO INVENTAIRE
sudo bash scripts/validate-after-reboot.sh PREUVE_AVANT PREUVE_APRES LAB_ID UUID_DMI SCENARIO INVENTAIRE
```

Contrôler l’état de phase avec l’inventaire root:root et 0600 prévu par la [qualification de stockage](../../../docs/storage-qualification.md). Les scripts lisent l’état du stockage.

Codes de résultat usuels · 0 assertions réussies, 1 assertion échouée, 2 arguments invalides, 3 cible ou état de stockage refusé, 4 observation partielle lorsqu’un contrôle est omis. Les preuves RHEL 10 restent en attente.

## P18-M01

Relever UUID, rattachement PV et signatures avant et après. Observer l’absence des objets temporaires retirés et confirmer les deux membres du groupe et la taille d’extent.

## P18-M02

Calculer valeurs avant et après, comparer les SHA-256 et rejouer les contrôles de taille et d’intégrité après nouveau boot. Le remontage manuel est permis pour relire ces témoins dans P18.
