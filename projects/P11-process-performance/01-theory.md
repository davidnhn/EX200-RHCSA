# Processus, ressources et réglages

Un processus détient un espace d’adressage et des ressources ouvertes. Ses threads partagent cet espace, avec chacun une pile, un TID et un contexte d’ordonnancement. Linux expose des identités numériques PID, PPID et TID. Un PID peut être recyclé dès que le parent a récolté la sortie. L’identité de la charge associe donc PID, tick de création de /proc, UID, arguments exacts et marqueur de séance. Un pidfd ouvert sur une instance conserve son identité malgré la réutilisation éventuelle du PID.

| État | Sens et conséquence |
| --- | --- |
| R | En cours d’exécution ou exécutable. |
| S | Sommeil interruptible, souvent attente d’événement. |
| D | Attente noyau non interruptible, souvent liée à des E/S. Un signal peut rester en attente. |
| T | Arrêt par contrôle de tâche ou traceur. |
| Z | Travail déjà terminé, statut de sortie encore à récolter avec wait par le parent. Signaler le zombie ne libère pas son entrée. |

Un orphelin actif est réadopté par le sous-récolteur ou PID 1 du namespace. Un job Bash est un ensemble de processus que le shell interactif suit par numéro %n et groupe de processus. Le job au premier plan reçoit la saisie et les signaux du terminal. Ctrl-Z suspend le groupe, bg le reprend en arrière-plan, fg lui rend le terminal. Une fermeture de session peut envoyer SIGHUP, auquel un programme peut répondre par une recharge, une sortie ou une politique explicite. TERM laisse une chance de nettoyer. KILL et STOP ne sont pas interceptables. CONT reprend l’exécution. Après une reprise, confirmer le PID et l’état.

La charge moyenne sur 1, 5 et 15 minutes inclut les tâches exécutables et les attentes non interruptibles. Elle dépend du temps et du nombre de vCPU. Le %CPU de top est mesuré pendant l’échantillon, celui de ps est souvent une moyenne sur la vie du processus. VSZ représente l’espace virtuel réservé. RSS estime les pages résidentes, avec des pages éventuellement partagées entre processus. Swap représente les données déplacées hors RAM, tandis que free affiche aussi la mémoire disponible après récupération de certains caches. Lire séparément charge, CPU, RSS et entrées/sorties.

Le noyau arbitre la part de CPU entre tâches normales, compte tenu des cgroups et des politiques d’ordonnancement. NI va de -20 à 19. Une valeur plus élevée réduit le poids d’une tâche normale en concurrence. Un compte ordinaire peut généralement augmenter NI de ses tâches. Une baisse dépend des limites ou de droits comme CAP_SYS_NICE. TuneD applique un profil global de réglages par greffons, ce qui peut toucher les E/S et le noyau. Distinguer profil recommandé, actif, réglages vérifiés et activation durable du service. [Guide TuneD RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/monitoring_and_managing_system_status_and_performance/optimizing-system-performance-with-tuned)
