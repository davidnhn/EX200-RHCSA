# Recette P19

Les tests automatisés du [manifeste](../objectives.yaml) utilisent des entrées contrôlées. La recette de l’invité suit le [protocole de validation](../../../docs/vm-validation.md). Citations distinctes pour toutes les preuves de boot dans la commande.

```text
sudo bash scripts/validate.sh LAB_ID UUID_DMI SCENARIO INVENTAIRE
sudo bash scripts/validate-after-reboot.sh PREUVE_AVANT PREUVE_APRES LAB_ID UUID_DMI SCENARIO INVENTAIRE
```

Contrôler l’état de phase avec l’inventaire root:root et 0600 prévu par la [qualification de stockage](../../../docs/storage-qualification.md). Les scripts lisent l’état du stockage.

Codes de résultat usuels · 0 assertions réussies, 1 assertion échouée, 2 arguments invalides, 3 cible ou état de stockage refusé, 4 observation partielle lorsqu’un contrôle est omis. Les preuves RHEL 10 restent en attente.

## P19-M01

Consigner le diff fstab, le résultat de findmnt --verify, les unités générées et la zone swap. Observer les données existantes et les nouvelles tailles.

## P19-M02

Capturer avant et après le boot. Rejouer avant tout montage ou swapon manuel de la séance. Vérifier la source, les options, la capacité et l’empreinte du témoin.
