# Recette P20

Les tests automatisés du [manifeste](../objectives.yaml) utilisent des entrées contrôlées. La recette de l’invité suit le [protocole de validation](../../../docs/vm-validation.md). Citations distinctes pour toutes les preuves de boot dans la commande.

```text
sudo bash scripts/validate.sh LAB_ID UUID_DMI SCENARIO manual|persistent
sudo bash scripts/validate.sh LAB_ID UUID_DMI SCENARIO autofs MARQUEUR
sudo bash scripts/validate.sh LAB_ID UUID_DMI SCENARIO expiry MARQUEUR PREUVE_DEBUT
sudo bash scripts/validate-after-reboot.sh PREUVE_AVANT PREUVE_APRES LAB_ID UUID_DMI SCENARIO persistent|autofs [MARQUEUR]
```

Le mode manual --io demande explicitement des écritures temporaires sous les identités dédiées. Le mode autofs ou expiry déclenche à la demande les cartes localement approuvées.

Codes de résultat usuels · 0 assertions réussies, 1 assertion échouée, 2 arguments invalides, 3 cible ou état de stockage refusé, 4 observation partielle lorsqu’un contrôle est omis. Les preuves RHEL 10 restent en attente.

## P20-M01

Confirmer la zone et root_squash sur infra01. Depuis server01, constater une écriture et deux refus. Relever le démontage manuel et l’identité des comptes.

Depuis la copie protégée sur infra01, appeler `sudo bash scripts/server-proof.sh LAB_ID UUID_DMI SCENARIO`. Le contrôle compare les exports effectifs et les UID/GID du répertoire désigné. Lier cette observation aux droits et essais du client. Une erreur de provenance ou un lien symbolique du dossier probe invalide l’essai d’écriture.

## P20-M02

Montrer l’état avant accès, le montage NFS après accès et l’expiration en absence de parcours. Après un reboot du client, vérifier persistent et autofs dans deux appels, avant toute modification.

Un montage hard peut garder des opérations en sommeil noyau même après le signal de timeout. Si cela arrive, travailler depuis la console, garder le répertoire courant hors des montages, inventorier les tâches en D et les sources avec la table de montages sans traversal. Rétablir en priorité le service NFS ou le lien depuis infra01 identifiée. Attendre la fin des E/S et vérifier les données avant un démontage normal. Si la reprise n’aboutit pas, faire décider l’arrêt contrôlé et la restauration du snapshot par le responsable de séance. Un umount forcé ou paresseux change la vue des montages et ne répare pas une écriture en attente. Le lab conserve ses montages hard.
