# Reconstituer la chronologie d’un changement

## P13-E01

Jeu autonomous. Partir d’un journal encore volatile sur le snapshot isolé. Configurer une rétention persistante. Émettre un événement warning (4) pour l’instance autonomous et un message syslog distinct. Reconstituer une fenêtre en UTC et expliquer ce qui relève du journal, du noyau et du fichier rsyslog lorsque présent. Après reboot, retrouver l’événement dans son boot d’origine, puis montrer l’absence avec le même marqueur dans le boot courant.
