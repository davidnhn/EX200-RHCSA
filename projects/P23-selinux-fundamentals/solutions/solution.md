# Correction P23

Dans autonomous, comparer user_home_t au type attendu provenant de la règle livrée pour /var/www/html et restaurer le contexte avec restorecon -v. Relever l’AVC avant correction et une réponse HTTP 200 après. Pour challenge, préparer l’alias Apache fourni et confirmer sa syntaxe, puis définir la règle locale httpd_sys_content_t sur /srv/ex200-p23-challenge(/.*)? et appliquer restorecon aux seuls fichiers de ce répertoire. Contrôler que la règle reste effective après restauration et reboot.

P23-I01. Après lecture des AVC, vérifier d’abord que le refus correspond au bon fichier et au domaine httpd_t. Corriger le mauvais type par restorecon quand la règle existante suffit. P23-I02. Ajouter la seule règle de chemin qui manque, sans élargir le domaine ou laisser permissive. Réappliquer la politique d’étiquetage et vérifier la réponse, le mode déclaré et le mode courant.
