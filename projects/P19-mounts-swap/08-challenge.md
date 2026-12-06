# Mise en service durable sous contraintes

## P19-C01

35 minutes hors reboot, jeu challenge. Conserver A1 ext4 de 1024 Mio et son témoin. Ajouter A2 XFS de 768 Mio label E19CEXTRA, B1 PV de 4096 Mio dans ex200-p19-challenge, un LV ext4 de 2048 Mio et un LV swap de 512 Mio. Le boot suivant doit activer les trois montages et la swap par les identifiants du scénario. Justifier que le système démarre dans la cible normale et que les entrées antérieures de fstab sont conservées.
