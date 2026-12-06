# Correction P14

Comparer la console à l’inventaire et exécuter chaque étape sur le snapshot dédié. Un arrêt électrique simulé peut perdre des écritures et ne constitue pas un arrêt normal. Pour un boot ponctuel, préférer GRUB et relever /proc/cmdline, systemctl is-active et la disponibilité des montages. Revenir ensuite à un boot ordinaire et conserver son boot ID.

### Récupération du compte de lab

Sur le clone jetable, après identification de la bonne racine et montage par le support de secours RHEL 10, utiliser chroot /mnt/sysroot. Vérifier de nouveau la marque de l’installation avant de changer le mot de passe avec passwd NOM_DU_COMPTE_FICTIF en saisie interactive. Si le jeu du clone utilise root comme unique compte de récupération, le choix doit être enregistré dans l’inventaire de cette séance. Ne jamais copier le mot de passe ou le hash. Quitter le chroot puis le mode secours et redémarrer sans l’ISO. Le mode secours RHEL peut programmer un réétiquetage SELinux au prochain boot. Suivre la procédure de l’invité et observer jusqu’à son terme. Si l’installation démarre et que le contexte du fichier modifié diverge, rétablir son contexte depuis la console qualifiée avec restorecon -v /etc/shadow. Contrôler matchpathcon -V /etc/shadow et getenforce puis tester une vraie ouverture de session du compte. Prévoir un nouveau boot normal et la restauration du snapshot. Si le réétiquetage ou l’accès échoue, restaurer le clone avant de reprendre avec le manuel de la version installée.

### État durable

Appliquer systemctl set-default multi-user.target puis grubby --update-kernel sur le noyau par défaut déterminé et les arguments du jeu. Avant le boot, lire les valeurs déclarées. Après le boot, confronter /proc/cmdline, uname -r, grubby et l’état de la cible. En cas de retour arrière, restaurer les valeurs précises relevées au prévol et rejouer le démarrage.

P14-I01 est causé par une surcharge prioritaire de la ligne du noyau ou une entrée différente. Comparer la commande réellement reçue et démarrer sans édition. P14-I02. Si la marque du système réparé ne correspond pas, arrêter et restaurer. Si le contexte diverge, appliquer la correction SELinux prévue puis tester l’accès explicitement en enforcing. Un démarrage seul ne valide pas la récupération.
