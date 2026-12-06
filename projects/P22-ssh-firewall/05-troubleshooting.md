# Incidents SSH et pare-feu

## P22-I01

La bannière est disponible, mais la connexion par clé est refusée. Contrôler le compte, les permissions et l’identité de la clé visée. Comparer la valeur issue de sshd -T au journal. Un changement inattendu de clé hôte demande une nouvelle vérification indépendante.

## P22-I02

L’accès IPv4 paraît limité, mais IPv6 répond depuis le pair non autorisé ou la règle disparaît après reboot. Examiner les zones actives, les sources, les règles concurrentes et les deux états. Conserver la possibilité de revenir par la console.
