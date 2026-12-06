# Démarche de dépannage

1. Décrire le résultat attendu, le symptôme reproductible et la fenêtre de temps. Identifier la VM et le boot courant.
2. Relever les preuves avec des lectures ciblées. Partir de la requête qui échoue, puis descendre vers l’écoute, le service, le réseau, les permissions et la politique selon le chemin pris.
3. Formuler une hypothèse et choisir un test qui peut l’infirmer. En cas de services dépendants, prouver séparément le fonctionnement de chaque dépendance.
4. Documenter la cause racine et appliquer une correction minimale et réversible sur la cible.
5. Rejouer la requête initiale, les refus attendus et les vérifications de persistance nécessaires. Noter le contrôle préventif à retenir.

| Symptôme | Première preuve à chercher | Bifurcation utile |
| --- | --- | --- |
| Service actif, client en échec | Réponse locale et interface d’écoute | Si la réponse locale fonctionne, comparer depuis le pair, puis vérifier résolution, route et filtrage. |
| Service HTTP refusé avec SELinux | Horodatage du refus, domaine du processus et contexte de l’objet | Comparer étiquettes, type du port et booléens attendus en gardant enforcing. |
| Volume plus grand, espace inchangé | Taille du bloc et taille du système de fichiers | Si le LV a grandi, vérifier l’état et le type du système de fichiers avant de l’étendre. |
| Entrée de montage correcte en apparence | Source résolue, type et options vus par le noyau | Contrôler l’UUID ou le label, puis les dépendances de montage et le journal du démarrage. |
| Un timer n’exécute rien | Prochain déclenchement et journal de l’unité appelée | Vérifier ensuite calendrier, activation et résultat du service. |
| Une application Flatpak ne s’installe pas | Portée, origine, runtime et branche | Vérifier contenu du dépôt local et signature avant d’étudier le démarrage de l’application. |

Les chapitres `05-troubleshooting.md` donnent les symptômes à reproduire. Dans les corrigés, commencer par le contrôle qui permet d’écarter une hypothèse. Si un résultat reste NOT_TESTED, résoudre son prérequis puis rejouer depuis le rôle prévu. Si la garde est refusée, revoir l’identité et le périmètre sur la console. [Guide de démarrage](demarrage.md) · [Catalogue des projets](../projects/README.md)
