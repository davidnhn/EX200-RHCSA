# Recettes de préparation P25

Sur RHEL 10 qualifié, restaurer à froid une base nominale propre à chaque jeu en suivant P21, P22 et P24 selon leurs rôles. Capturer l’instantané, l’UUID DMI, le boot ID, la zone active et permanente, les empreintes des seules clés publiques fictives et le SHA-256 des témoins. Constater une réussite depuis chaque pair prévu avant d’introduire les écarts. Conserver ces informations dans le relevé privé de la séance.

| Jeu | Écarts fixes après la recette nominale | Témoin à relever avant remise |
| --- | --- | --- |
| guided | Installer alpha version 1.0-1 à partir des fichiers signés du jeu. Rendre la version suivante disponible depuis le seul dépôt de lab. Appliquer le plan `inject-fault.sh LAB_ID UUID_DMI --dry-run` puis `--apply`. | Instance inactive et encore enabled, réponse guidée absente depuis server02, métadonnée signée disponible. |
| autonomous | Affecter transitoirement user_home_t au seul `/srv/ex200-p24-autonomous/probe.txt`. Remplacer uniquement la clé publique du compte fictif autonome par le témoin. Enlever la rich rule SSH autorisant `fd52:4853:4100:10::10/128` de la zone de séance dans ses deux états. | HTTP 403 pour ce fichier, témoin de refus toujours 403, backend encore joignable, clé approuvée refusée, bravo installé et IPv6 du lab toujours routable. |
| challenge | Affecter transitoirement user_home_t au seul témoin Web challenge. Laisser le timer de challenge individuel arrêté. Déclarer `192.0.2.53` comme DNS dans le profil P21 de séance depuis la console, sans toucher aux routes et sans modifier le segment. Si l’évaluateur fournit un export NFS, laisser son automontage absent. | Requête DNS directe à infra01 correcte et résolution par défaut indisponible, timer installé et inactif, charlie installé, preuve du témoin de stockage initial uniquement si l’inventaire est qualifié. |

Confirmer `ex200-p15-challenge.timer` et relever séparément le token de séance de P15. Les opérations autres que l’arrêt de l’instance guidée sont manuelles en console. Arrêter la préparation sur tout écart inattendu.

Exécuter `check-initial.sh LAB_ID UUID_DMI SCENARIO` depuis la copie revue. Le statut 4 demande encore le relevé externe. Après les mesures, arrêter les VM, restaurer leurs instantanés attestés et rejouer le prévol. Le volet stockage est réservé à une séance déjà qualifiée.
