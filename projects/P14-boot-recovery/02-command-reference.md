# Démarrer, cibler et restaurer

| Tâche | Commande, effet et preuve |
| --- | --- |
| Arrêt et reboot | systemctl poweroff et systemctl reboot engagent l’arrêt ordonné. shutdown -h +2 planifie un arrêt à deux minutes et shutdown -c annule l’arrêt en attente. Relever état VirtualBox, boot ID et journal du boot précédent selon le scénario. |
| Choisir une cible ponctuelle | Dans la console GRUB, éditer l’entrée en mémoire et ajouter systemd.unit=rescue.target ou emergency.target à la ligne du noyau. Confirmer l’option dans /proc/cmdline et la cible active. Revenir à un boot ordinaire. |
| Jouer la transition runtime | systemctl isolate multi-user.target change l’ensemble d’unités dans le boot courant. Cela peut fermer des connexions et stopper des services. Utiliser la console du lab et conserver une voie de retour. |
| Fixer le défaut | systemctl get-default lit le défaut. sudo systemctl set-default multi-user.target fixe le défaut du prochain boot. systemctl is-active --quiet multi-user.target constate une cible atteinte. |
| Identifier une entrée | grubby --default-kernel renvoie le chemin du noyau par défaut. grubby --info=ALL montre les entrées et leurs arguments. Lire uname -r et /proc/cmdline pour le noyau en cours. |
| Ajuster une entrée | sudo grubby --update-kernel="$kernel" --args="$param" change cette entrée. --remove-args="$param" retire le réglage de l’entrée désignée. Utiliser l’entrée et la valeur relevées au prévol. |
| Récupérer une installation | Le mode de secours du DVD officiel peut monter l’installation sous /mnt/sysroot. findmnt et les marqueurs vérifiés identifient la cible. chroot /mnt/sysroot fixe la racine apparente de la commande de maintenance, puis exit en ressort. |
| Vérifier SELinux | getenforce lit l’état courant. Sur l’installation démarrée, matchpathcon -V FICHIER vérifie le contexte sur disque, et restorecon -v FICHIER restaure le type attendu par la politique. Documenter l’accès rétabli et le boot stable. |

[Arguments du noyau sous RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/managing_monitoring_and_updating_the_kernel/configuring-kernel-command-line-parameters) · [Mode de secours du support RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html-single/getting_the_most_from_your_support_experience/getting_the_most_from_your_support_experience) · Pages locales man grubby, dracut.cmdline, systemd.special, systemd.target et shutdown.
