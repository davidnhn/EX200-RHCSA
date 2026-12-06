# Interroger les trois couches

| Objectif | Commande, options et portée |
| --- | --- |
| Identifier la carte | nmcli device status indique nom, type et profil courant. nmcli device show INTERFACE détaille les adresses et DNS courants. ip link show dev INTERFACE lit MAC et état noyau. |
| Lire le profil | nmcli connection show répertorie nom et UUID. --active filtre les connexions actives. nmcli -g PROPRIETE connection show uuid UUID lit un champ de la connexion déclarée. |
| Écrire puis appliquer | nmcli connection add type ethernet ifname INTERFACE con-name NOM crée un profil. nmcli connection modify uuid UUID modifie ses propriétés. connection up uuid UUID active, down retire l’état actif et delete efface uniquement le profil ciblé par UUID. Une transition peut couper la session. |
| Adresses et routes | ip -4 address show dev INTERFACE et ip -6 address show dev INTERFACE séparent les familles. ip route et ip -6 route consultent les routes principales. Ajouter show table all et ip rule pour la vue d’isolation. ip neigh show dev INTERFACE lit les voisins découverts. |
| Disponibilité | ping -4 -c 2 -W 2 IP et ping -6 -c 2 -W 2 IP bornent le nombre et l’attente. ss -ltn montre les sockets TCP à l’écoute. Vérifier aussi la connexion du pair. |
| Nom et NSS | hostnamectl --static et hostnamectl --transient lisent les deux noms. hostnamectl set-hostname NOM fixe le nom voulu du lab. getent hosts NOM et getent ahosts NOM interrogent NSS. Préciser ahostsv4 ou ahostsv6 pour la famille. |
| DNS | dig +time=2 +tries=1 @10.200.10.10 NOM A interroge explicitement infra01. AAAA demande IPv6 comme donnée. @fd52:4853:4100:10::10 emploie le transport IPv6. Sans @, dig utilise le résolveur configuré. |

**EX200.** Configuration double pile, résolution et activation au démarrage. **Compléments.** Ordre NSS, routage par règles et diagnostic des voisins. Lire man nmcli, nm-settings-nmcli, ip-route, resolv.conf et nsswitch.conf.
