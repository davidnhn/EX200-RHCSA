# Recette P20

Les tests automatisés du [manifeste](../objectives.yaml) utilisent des entrées contrôlées. La recette de l’invité suit le [protocole de validation](../../../docs/vm-validation.md). Citations distinctes pour toutes les preuves de boot dans la commande.

```text
sudo bash scripts/validate.sh LAB_ID UUID_DMI SCENARIO manual|persistent|autofs|expiry
sudo bash scripts/validate-after-reboot.sh PREUVE_AVANT PREUVE_APRES LAB_ID UUID_DMI SCENARIO persistent|autofs
```

Le mode manual --io demande explicitement des écritures temporaires sous les identités dédiées. Le mode autofs ou expiry déclenche à la demande les cartes localement approuvées.

Codes de résultat usuels · 0 assertions réussies, 1 assertion échouée, 2 arguments invalides, 3 cible ou état de stockage refusé, 4 observation partielle lorsqu’un contrôle est omis. Les preuves RHEL 10 restent en attente.

## P20-M01

Confirmer la zone et root_squash sur infra01. Depuis server01, constater une écriture et deux refus. Relever le démontage manuel et l’identité des comptes.

## P20-M02

Montrer l’état avant accès, le montage NFS après accès et l’expiration en absence de parcours. Après un reboot du client, vérifier persistent et autofs dans deux appels, avant toute modification.
