# Monter un espace de fichiers distant

```mermaid
flowchart LR
    O[Compte client UID/GID] --> C[VFS et client NFS]
    C --> Q[Requête NFSv4.2 sur TCP 2049]
    Q --> S[infra01 · export autorisé]
    S --> A[Contrôle root squash, UID/GID et modes Unix]
    A --> F[Données et témoins]
```

Le serveur NFS expose un arbre. Le client le monte, de manière ponctuelle, persistante ou à la demande. NFSv4 regroupe des fonctions réseau historiques qui, sous NFSv3, font souvent intervenir rpcbind et mountd. Le port de trafic NFSv4 usuel est TCP 2049. showmount parle au protocole MOUNT et ne suffit pas pour établir qu’un serveur v4 répond au client. Observer une vraie requête et la source précise, puis confirmer la version et les options dans findmnt et nfsstat -m.

Dans le profil AUTH_SYS de ce lab isolé, le serveur reçoit les identités numériques. Le même nom de compte avec deux UID différents ne reçoit pas les mêmes droits. root_squash associe le root client à l’identité anonyme lors de l’accès au serveur, et les permissions Unix de l’export s’appliquent à l’identité résultante. Les ACL, le mapping NFSv4 et Kerberos peuvent améliorer le contrôle d’un déploiement professionnel. Garder root_squash, conserver SELinux enforcing et n’ouvrir le trafic qu’à la zone de lab. En cas d’AVC, diagnostiquer le type SELinux du chemin et la politique prévue.

```mermaid
stateDiagram-v2
    [*] --> Attente
    Attente --> Montage : premier accès à une clé
    Montage --> Actif : export joignable
    Actif --> Attente : expiration sans usage
    Montage --> Attente : clé ou source invalide
```

Autofs détient un point de déclenchement dans le noyau. La carte indirecte associe une clé relative à un export sous une racine commune. La carte directe associe par /- un chemin absolu à une source. Le timeout d’inactivité rend le démontage possible quand aucun processus ne garde de référence. Une simple lecture de la table des montages devrait observer l’état sans traverser les points. cd, ls d’une clé ou une surveillance avec stat peuvent relancer l’activité. Les montages NFS hard réessaient des opérations réseau interrompues selon la politique du client. Une opération avec le serveur absent peut attendre dans le noyau, même derrière une garde en durée utilisateur. Isoler ces essais et rétablir la source avant de réessayer.

Côté EX200, les gestes évalués sont client. Préparer infra01 et ses exports fait partie du montage du laboratoire. [Montages NFS RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/managing_file_systems/mounting-nfs-shares) · [Autofs RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/managing_file_systems/mounting-file-systems-on-demand)
