# Préparation NFS et client

Le [modèle serveur](nfs.exports.example) est réservé à infra01 et au seul client d’exercice. L’[entrée master](ex200.master.example) associe une [carte indirecte](auto.ex200-p20-indirect.example) et une [carte directe](auto.ex200-p20-direct.example). Les deux fichiers auto.* sont installés avec leurs noms sans .example sous /etc. Remplacer le jeu guidé dans les sources et dans la clé indirecte. Les chemins de montage restent identiques. Fusionner seulement ces entrées dans la configuration approuvée du client.
