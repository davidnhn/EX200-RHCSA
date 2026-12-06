# Récupération GRUB sans DVD · P14-G06

Utiliser exclusivement un clone EX200 jetable et autorisé, réinscrit avec son propre DMI. Avant tout démarrage, relever l’identité du clone et son VDI système, retirer ses connexions externes et constater un snapshot à froid restaurable. Désigner un seul compte local fictif administrateur. Comparer les versions de GRUB, dracut et RHEL depuis un boot normal du clone. Vérifier la présence de rd.break dans man dracut.cmdline et conserver la console VirtualBox ouverte.

La documentation Red Hat confirme la présence du shell dracut dans RHEL 10. Red Hat documente également la séquence GRUB et /sysroot dans son guide RHEL 10 pour RISC-V. La transposition au clone x86_64 du laboratoire reste à éprouver avec son noyau, son initramfs et sa politique locale. Un GRUB verrouillé ou un volume chiffré sans accès légitime met fin à l’essai sur cet état. [Dracut dans RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/interactively_installing_rhel_from_installation_media/troubleshooting-at-the-start-of-the-installation) · [Procédure Red Hat rd.break, annexe A](https://api.access.redhat.com/articles/7117031)

1. Dans GRUB sur le clone, sélectionner l’entrée autorisée et éditer sa ligne de noyau, en ajoutant rd.break pour ce seul démarrage. Démarrer l’entrée modifiée et constater le shell avant le transfert depuis l’initramfs.
2. Confirmer le montage /sysroot, sa provenance inventoriée et la marque du clone. Seulement après accord du responsable du lab, remonter cette racine en écriture avec mount -o remount,rw /sysroot. Entrer dans la racine installée avec chroot /sysroot. Si l’identité ou le point de montage diffère, arrêter la séance et restaurer le clone.
3. Modifier en saisie interactive uniquement le mot de passe du compte fictif assigné, avec passwd NOM_DU_COMPTE. Préparer le réétiquetage avec touch /.autorelabel dans le chroot, selon la procédure reconnue sur l’invité. Sortir du chroot, puis du shell dracut et suivre le démarrage et le réétiquetage en console.
4. Capturer un boot normal sans rd.break, un getenforce à Enforcing, matchpathcon -V /etc/shadow et une véritable ouverture de session locale avec le compte fictif. Confirmer ses droits par une lecture d’identité sous sudo si le compte en dispose. Refaire un démarrage normal et rétablir le snapshot. Garder hors du rapport le secret, son hash et les journaux bruts.

| Chemin | Environnement et racine |
| --- | --- |
| GRUB sans DVD | Noyau et initramfs installés. Arrêt dracut avant le transfert à la vraie racine, généralement sous /sysroot. Requiert l’accès autorisé au menu et un initramfs exploitable. |
| Support officiel | Noyau et environnement du média. Le menu Rescue monte la racine de l’installation sous /mnt/sysroot. Cette voie reste disponible si l’initramfs installé est inutilisable et le média accessible. |

La preuve de console porte sur la mutation exacte dans le clone, puis sur l’accès rétabli et le retour arrière. Le validateur normal de P14 ne réalise aucune étape de récupération.
