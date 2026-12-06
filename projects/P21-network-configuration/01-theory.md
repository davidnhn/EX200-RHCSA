# De la carte au service

```mermaid
flowchart LR
    A[MAC du seul adaptateur VirtualBox interne] --> D[Interface du noyau]
    D --> P[Profil NetworkManager par UUID]
    P --> I[IPv4 /24 et IPv6 /64]
    I --> R[Routes connectées et voisins]
    R --> N[DNS interne]
    R --> S[Socket et service]
    N --> G[NSS et nom demandé]
```

Le nom d’interface sert au noyau, la MAC lie la carte à l’inventaire et l’UUID distingue les profils même lorsque leurs noms se ressemblent. Un profil de type ethernet déclare les paramètres à appliquer. NetworkManager retient un état enregistré et n’en applique qu’un à la carte. connection.autoconnect vaut yes pour un démarrage automatique, mais une autre connexion concurrente, un lien indisponible ou un ancien état peut changer le résultat. Une commande ip address add modifie l’état courant sans créer un profil durable.

IPv4 en /24 et IPv6 en /64 associent des préfixes à une interface. L’adresse IPv6 fe80::/10 est link-local. Une destination de ce type doit être associée à un lien, par exemple ping -6 fe80::…%INTERFACE. ARP en IPv4 et Neighbor Discovery en IPv6 résolvent le voisin sur le segment. Les routes et règles choisissent l’interface et la source. Une route par défaut étend la décision à toute destination hors préfixe. Le profil de formation interdit défaut, passerelle, transfert et toute seconde carte. Le prévol P00 vérifie précisément ce périmètre, indépendamment du but d’un devoir P21.

Le nom statique est sauvegardé, tandis qu’un nom transitoire peut provenir de la session système ou du réseau. NSS choisit les sources selon nsswitch.conf, souvent fichiers locaux puis DNS. Une entrée /etc/hosts peut donc masquer l’absence de DNS. dig interroge le DNS sans consulter l’ordre NSS et peut pointer un serveur précis. /etc/resolv.conf peut être géré par NetworkManager ou un gestionnaire de résolution local. Vérifier la configuration déclarée et le chemin réellement emprunté. L’activation d’un service et la présence d’un socket ne valent pas une réponse depuis un pair. [Réseau RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html-single/configuring_and_managing_networking/index)
