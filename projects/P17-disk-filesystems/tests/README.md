# Recette P17

Les tests automatisés du [manifeste](../objectives.yaml) utilisent des entrées contrôlées. La recette de l’invité suit le [protocole de validation](../../../docs/vm-validation.md). Citations distinctes pour toutes les preuves de boot dans la commande.

```text
sudo bash scripts/validate.sh LAB_ID UUID_DMI SCENARIO INVENTAIRE [mounted|unmounted]
sudo bash scripts/validate-after-reboot.sh PREUVE_AVANT PREUVE_APRES LAB_ID UUID_DMI SCENARIO INVENTAIRE [mounted|unmounted]
```

Contrôler l’état de phase avec l’inventaire root:root et 0600 prévu par la [qualification de stockage](../../../docs/storage-qualification.md). Les scripts lisent l’état du stockage.

Codes de résultat usuels · 0 assertions réussies, 1 assertion échouée, 2 arguments invalides, 3 cible ou état de stockage refusé, 4 observation partielle lorsqu’un contrôle est omis. Les preuves RHEL 10 restent en attente.

## P17-M01

Comparer les tables, le PARTUUID de l’entrée temporaire avant/après sa suppression et le média parent. Garder la preuve de restauration et l’état initial attendu.

## P17-M02

Relever findmnt, df et l’I/O effective sur les trois points. Après démontage, prouver l’absence de montage. Après un nouveau boot, confirmer les signatures avant le remontage manuel et relire les témoins.
