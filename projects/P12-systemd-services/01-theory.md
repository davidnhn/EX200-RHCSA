# Supervision, ordonnancement et installation des unités

PID 1 reçoit des demandes et construit un graphe de transactions sur des unités de types divers. Une unité distingue le chargement de sa définition, son état actif et son état d’installation. start change l’état courant. enable crée les liens décrits par Install pour un prochain boot. --now combine la création des liens et le démarrage. systemctl list-units montre surtout les unités chargées, tandis que list-unit-files porte sur les fichiers et liens installés.

```mermaid
flowchart LR
    T[multi-user.target] -->|WantedBy via enable| H[Service HTTP]
    H -->|Requires et After| R[Oneshot de préparation]
    H -->|Wants et After| N[network-online.target]
    P[server02] -->|GET /health| H
```

Wants tire une dépendance souple. Requires demande qu’elle soit démarrée et, avec After, empêche le service de poursuivre si elle échoue. After et Before règlent l’ordre quand les deux entrent dans la transaction. Par lui-même, After ne lance aucune unité. network-online.target nécessite aussi un service de wait-online adapté si l’on compte sur une adresse prête. L’application voit un refus de bind tant que cette adresse manque.

Type=simple considère le service démarré dès le fork initial. exec attend que l’exécutable ait pu être démarré. oneshot attend le retour du programme et RemainAfterExit garde alors l’état active (exited). forking attend la fin du processus parent et a souvent besoin de PIDFile. notify attend READY=1 transmis à systemd par une application conçue pour ce protocole. active/activating/inactive/failed décrivent des états différents d’un succès applicatif. Une unité peut être ready côté systemd et répondre 503 ou être filtrée. Le contrôle final exige la réponse attendue depuis le pair.

Les unités du fournisseur sont sous /usr/lib/systemd/system et les surcharges administrateur sous /etc/systemd/system. /run/systemd/system porte certaines définitions éphémères. Les drop-ins *.service.d/*.conf ajoutent ou surchargent une section. Pour remplacer un ExecStart dans un drop-in, vider d’abord la directive. daemon-reload recharge les définitions et dépendances. reload s’adresse au service courant et exige une action de recharge supportée. restart réexécute le service. Un redémarrage automatique se règle avec Restart et la politique de limitation, indépendamment de l’activation au boot.

La directive User réduit les droits sur les ressources, Group fixe le groupe primaire. Environment transmet des paires non sensibles sans évaluateur Bash. stdin, stdout et stderr peuvent être attachés à des ressources fixées par systemd. La fixture envoie stdout et stderr au journal. Le code de sortie et les champs Result et ExecMainStatus gardent le motif de panne. SELinux reste enforcing et les AVC se diagnostiquent avec les contextes et les journaux.
