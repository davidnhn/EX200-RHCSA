# Diagnostic de bout en bout

Un signal utilisateur est l’effet observable d’une série de dépendances. Une panne de résolution n’équivaut pas à une panne de lien. Un état active de systemd ne dit pas si la requête atteint le bon port depuis le bon pair. Un test local qui réussit peut laisser un défaut de routage, d’identité ou de filtrage. Modéliser l’interface entre chaque couche et noter ses préconditions.

~~~mermaid
flowchart LR
    O[Observer le symptôme] --> D[Délimiter rôle, boot et portée]
    D --> H[Formuler des hypothèses alternatives]
    H --> P[Tester via preuve locale et depuis un pair]
    P --> C[Corriger la plus petite cause démontrée]
    C --> V[Vérifier succès et refus attendus]
    V --> R[Rejouer au boot suivant]
~~~

Examiner la santé de la VM, les routes et les DNS avant de tracer une application. Comparer ensuite les données attendues, montages et permissions avec les politiques de service et de sécurité. Un refus SSH peut venir du routage, du pare-feu, de l’identité hôte, de la clé ou du compte. Le diagnostic commence donc par les observations indépendantes de cet ordre. Pour un défaut de contenu web, comparer socket, code HTTP, chemin local, contexte, domaine et AVC correspondant. Un dépôt visible ne prouve pas une transaction signée. Une trace de planification ne prouve pas son auteur. Un journal persistant se contrôle par l’identité du boot précédent.

Créer un instantané de départ par scénario. Conserver un témoin et un essai négatif attendu pour chaque modification. Prendre en compte les dates, les comptes et les points d’entrée de production d’une observation. Garder les preuves privées sur l’hôte de formation. [Méthode](../../docs/troubleshooting-guide.md)
