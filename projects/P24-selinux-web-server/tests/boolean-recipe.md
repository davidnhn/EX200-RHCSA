# Mesurer le relais confiné sous RHEL 10

Partir du snapshot qualifié avec httpd_t, SELinux enforcing, le backend privé disponible et la permission générale httpd_can_network_connect éteinte. Attester le boot ID, l’heure, l’objet exact et son inode. Garder hors dépôt les événements bruts.

1. Laisser le booléen ciblé éteint. Depuis le pair autorisé, constater séparément la réponse statique, le refus sur holdback et l’échec du relais. Relever le port de destination réel et l’AVC name_connect du domaine et de la fenêtre correspondants.
2. Activer le seul booléen ciblé de manière persistante. Retester les mêmes URL depuis le même pair. Le relais doit servir le témoin du backend. Le refus sur holdback et la permission générale éteinte doivent subsister.
3. Redémarrer. Relever un boot différent et les deux états du booléen, puis refaire les trois requêtes avant toute action manuelle.
4. Si le comportement diverge, mesurer la politique installée, le type du port et le ProxyPass avant d’attribuer un résultat. Conserver NOT_TESTED quand la recette RHEL 10 n’a pas été exécutée.
