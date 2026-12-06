# Incidents systemd

## P12-I01

Une surcharge locale a déplacé l’exécutable. La commande de démarrage échoue immédiatement et le nouveau chemin n’existe pas. Lire Result, ExecMainStatus, la définition fusionnée et les dernières lignes du journal.

## P12-I02

La définition vient d’être corrigée sur disque, mais la réponse distante vaut 503 ou l’unité échoue après start. Relever NeedDaemonReload, les dépendances, le mode de /run/ex200-p12-INSTANCE et l’état de l’oneshot avant tout nouvel essai. Si le serveur répond localement, contrôler aussi le port et la zone du pair.
