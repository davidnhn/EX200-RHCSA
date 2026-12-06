# Deux contrôles d’accès superposés

Unix applique le DAC à partir des propriétaires, du mode et des ACL. SELinux applique en plus la politique MAC. Un résultat DAC favorable n’autorise pas une opération que SELinux refuse. La politique targeted confine des services ciblés, dont Apache. Le Type Enforcement associe des types aux objets et des domaines aux processus et n’autorise une opération que lorsque la politique, sa classe et ses permissions le permettent.

```mermaid
flowchart LR
    H[Processus httpd_t] --> D[Contrôle Unix du fichier]
    D -->|autorise| T[Type Enforcement]
    T -->|httpd_sys_content_t| O[Lecture possible]
    T -->|user_home_t dans ce lab| A[Refus et AVC]
```

Un contexte courant suit utilisateur:role:type:niveau. Le type est déterminant dans ces exercices. Le niveau peut inclure catégories et plages. Le rôle intervient dans le domaine des processus. Les fichiers stockent leurs contextes en attributs étendus sur un FS qui les supporte. La politique de chemin contient les associations livrées par la distribution et les règles locales. chcon écrit le contexte courant du fichier. semanage fcontext enregistre la règle locale du chemin. restorecon applique ensuite la règle effective au fichier. Une étiquette posée uniquement par chcon peut disparaître lors d’un réétiquetage ou d’un restorecon.

Enforcing impose les refus. Permissive enregistre les violations sans bloquer dans les domaines concernés et sert à une observation de diagnostic bornée. Disabled signifie que la politique n’est pas appliquée. La séance pratique concerne enforcing et un bref passage contrôlé en permissive avec retour immédiat. Le mode courant lu par getenforce, SELINUX dans /etc/selinux/config et les arguments du noyau s’observent séparément. Un AVC indique notamment source, cible, classe, opération et décision. Lire l’identifiant d’événement et sa corrélation à la requête avant une correction. Une règle générée à partir d’un AVC peut élargir inutilement la politique. [Guide SELinux RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html-single/using_selinux/index)
