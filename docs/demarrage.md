# Démarrer le parcours EX200

Lire la [carte des objectifs](objectives-matrix.md), puis préparer le socle [P00](../projects/P00-lab-environment/README.md) et la [qualification RHEL 10](qualification-rhel10.md). Avec un seul invité disponible, commencer par les outils essentiels et garder les activités pair et stockage en attente. L’installation sur l’hôte et le travail dans l’invité sont deux étapes distinctes. Sur un poste sans DVD RHEL 10 vérifié, lire le parcours et utiliser les tests de dépôt pour constater la cohérence des fichiers. Les recettes VM restent à réaliser.

## Premier atelier

Ouvrir une session ordinaire dans server01 qualifiée. Dans le dépôt de travail, lire la théorie puis le guidé [P01](../projects/P01-linux-command-line/03-guided-lab.md). Préparer le workspace selon son README, faire un essai en notant le répertoire courant et les octets du témoin, puis appeler le validateur depuis la même identité. Comparer les fichiers attendus et les liens avec `stat` avant d’ouvrir un dossier autonome neuf. Garder deux observations dans l’espace local, par exemple la réussite avec le lien voulu et le diagnostic d’un lien cassé dans une copie de travail. Réutiliser la [référence rapide](command-reference.md) et le [guide des diagnostics](troubleshooting-guide.md).

## Révision par domaine

| Domaine | Premier passage | Vérification suivante |
| --- | --- | --- |
| D01 · Outils | P01 à P05 | Refaire archive et transfert depuis le pair approuvé. |
| D02 · Logiciels | P06 à P08 | Distinguer une source, une transaction et l’intégrité après installation. |
| D03 · Scripts | P09 à P10 | Vérifier les bornes, les espaces et les entrées invalides avec une nouvelle graine. |
| D04 · Exploitation | P11 à P14 | Rejouer un diagnostic d’unité, puis une observation du boot précédent. |
| D05 · Stockage local | P17 à P19 | Lier objets physiques, tailles et identifiants avant d’étendre un LV. |
| D06 · Systèmes de fichiers | P05, P17 à P20 | Vérifier lecture, montages et témoins après le reboot. |
| D07 · Maintenance | P07, P12 et P14 à P16 | Expliquer la différence entre activation au boot, événement planifié et mise à jour. |
| D08 · Réseau | P21 et P22 | Tester dans les deux familles depuis chaque pair prévu. |
| D09 · Identités | P04 | Refaire une nouvelle session et lire tous les droits sudo effectifs. |
| D10 · Sécurité | P05 et P22 à P24 | Corréler un contexte, le véritable service et le refus prévu. |

## Première simulation et suivi

Commencer par EX01 en apprentissage puis choisir un sujet thématique selon les points faibles. Suivre la [checklist de séance](exam-strategy.md) et le [protocole commun](../mock-exams/protocol.md). Utiliser la fiche de collecte ci-dessous avant d’ouvrir le corrigé.

| Quand | Noter |
| --- | --- |
| Avant un geste | Identifiant du critère, rôle, boot, fenêtre, objet et symptôme éventuel. |
| Après le geste | Commande ou observation, code réel, écart et pièce locale anonymisée. |
| Au second boot | Nouveau boot, même cible, réponse réelle et refus attendu, sans intervention. |
| À la révision | Domaine, temps perdu, indice utilisé, projet à refaire et prochain essai. |

Tenir les relevés sous les noms locaux ignorés par Git. [Suivi](../progress/learner/README.md)
