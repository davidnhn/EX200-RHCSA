# Autoriser une fonction Apache précise

```mermaid
flowchart LR
    C[Pair IPv4 ou IPv6] --> F[Firewalld · port d’exercice]
    F --> P[Port SELinux http_port_t]
    P --> H[Apache · httpd_t]
    H --> S[Contenu statique httpd_sys_content_t]
    H --> B[Booléen de relais]
    B --> I[Backend Apache fixe sur infra01, port 80]
    H --> X[Accès au fichier default_t refusé]
```

Le pare-feu contrôle l’arrivée des paquets. Le type SELinux du port peut autoriser ou refuser la liaison du socket par le domaine du daemon. Le service peut donc échouer au démarrage malgré l’ouverture firewalld. Le type d’un répertoire et de ses fichiers détermine en outre les accès qui restent permis à la requête. Une règle fcontext persistante permet de restaurer les contextes après modification ou relabel. Le processus sera observé dans httpd_t avec la politique targeted. Les chemins de l’exercice sont dédiés et la configuration Apache limite explicitement le document root ou l’alias.

Un booléen SELinux applique une partie conditionnelle de politique à tous les processus concernés sur la VM. Le booléen httpd_can_network_relay sert à un service Apache de relais direct ou inverse. Il permet des connexions auxquelles la politique du relais donne accès. Il n’exprime aucun contrôle par IP ou URL et augmente donc les ressources accessibles à ce domaine. Le scénario restreint indépendamment la destination à l’Apache d’infra01, sur le port HTTP attendu, sans proxy direct. Comparer sur l’invité le libellé et l’effet exacts du booléen via man httpd_selinux et semanage boolean -l. La permission plus générale httpd_can_network_connect reste éteinte. [Personnalisation SELinux d’Apache sous RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/using_selinux/configuring-selinux-for-applications-and-services-with-non-standard-configurations)
