# Reconnaître le serveur et limiter les clients

SSH négocie une connexion chiffrée, une identité hôte et l’authentification du compte. La clé privée du serveur permet de prouver sa possession. Le client épingle la clé publique ou son empreinte en known_hosts. ssh-keyscan observe ce que le réseau présente, qui peut différer de l’identité approuvée. Relever l’empreinte sur la console identifiée ou par un canal indépendant. Une clé de client approuvée dans authorized_keys permet au client de prouver qu’il détient la clé privée correspondante. Un agent garde les opérations de signature en mémoire et ne dispense pas de choisir le bon jeu de clés. BatchMode et les directives d’authentification de l’exercice empêchent les invites et le repli vers une autre méthode.

sshd applique des valeurs à partir du fichier principal, des inclusions et des blocs Match. La priorité peut varier selon le mot-clé et son contexte. sshd -t vérifie la configuration et les clés hôtes. sshd -T -C rend les paramètres effectifs pour un utilisateur, une adresse et un nom. StrictModes protège le compte d’entrées SSH modifiables par des tiers. Le rechargement du service affecte de nouvelles connexions. Garder la console et une session de référence pour vérifier le retour.

```mermaid
flowchart LR
    A[Pair autorisé] --> Z[Zone liée à la carte de formation]
    D[Pair de refus] --> Z
    Z --> R[Règles par source IPv4 et IPv6]
    R --> S[sshd et clé hôte épinglée]
    S --> K[Compte et authorized_keys]
```

Firewalld gère une politique usuellement traduite en règles nftables sous RHEL. Une zone s’applique par source ou interface, avec repli sur la zone par défaut si aucune association n’est pertinente. Des règles plus larges, une source attachée à une autre zone, une règle prioritaire ou une politique locale concurrente peuvent modifier la décision. Les services prédéfinis désignent des ensembles documentés de ports et protocoles. Une rich rule peut borner l’autorisation à une famille et une source. Une priorité négative s’examine avant les règles ordinaires de la zone. La configuration runtime agit maintenant, tandis que --permanent modifie l’état relu. --reload reconstruit l’état runtime à partir du permanent et écarte les changements temporaires. --runtime-to-permanent copie l’ensemble de la configuration courante, y compris les essais temporaires.

Un timeout n’établit pas à lui seul un filtrage. Vérifier la route et la source sur le pair, le service disponible depuis l’autre rôle au même moment et les règles effectives dans les deux familles. Comparer avec un refus SSH après connexion, qui prouve une décision différente. [Sécurisation des réseaux RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html-single/securing_networks/index)
