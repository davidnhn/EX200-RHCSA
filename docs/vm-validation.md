# Validation et preuves sur VM RHEL 10

## États de couverture

| État de registre | Critère |
| --- | --- |
| `planned` | Un objectif officiel est relié à un projet, à des scénarios, à des preuves attendues et à au moins un examen complet. |
| `partial` | Des artefacts existent, avec un périmètre restant identifié dans le rapport de lot. |
| `implemented` | Les sous-compétences disposent d’exercices et de solutions, de contrôles nominaux et négatifs, et d’un contrôle post-reboot lorsqu’il s’applique. Les tests statiques et unitaires concernés sont consignés. |
| `rhel10_verified` | Les contrôles applicables ont réussi sur RHEL 10 et un rapport permet de les rejouer. Il couvre cas négatifs, changement de boot et vérifications manuelles selon le scénario. |

Une couverture planifiée signifie que la compétence a une place dans le parcours. La matrice doit signaler toute compétence partielle et le [rapport de lot](../reports/lot-01.md) référence les preuves disponibles.

Pour un objectif implémenté, son projet principal déclare dans `objectives.yaml` les chemins du guidé, de l’autonome, du corrigé, du validateur et du test. Le champ booléen `persistent` commande la présence de `post_reboot`. Pour une couverture vérifiée, une entrée `evidence` identifie plateforme RHEL, version 10.x, VM de lab, date, résultat et rapport sous `reports/`. Une preuve persistante indique aussi `after_reboot: passed` et deux boot IDs distincts (`boot_before` et `boot_after`). Le contrôle de dossier vérifie l’existence, la cohérence de ces références et la présence de l’identifiant dans le rapport. La reproduction réelle reste documentée par les commandes, les observations et les résultats du rapport.

## Niveaux de preuve

| Niveau | Contexte | Exemples |
| --- | --- | --- |
| Statique | Poste de travail ou CI Linux | ShellCheck, shfmt, contrôle YAML, liens Markdown et cohérence des identifiants. |
| Unitaire | Processus isolé, fixtures ou commandes simulées | Bats, erreurs d’arguments, sorties de fonctions, garde-fous et droits insuffisants. |
| Intégration | Deux composants ou plus dans un environnement identifié | Fixtures de dépôt, collecte de rapport, scénario de service avec vrai client. Préciser le système utilisé. |
| VM RHEL 10 | VM avec le matériel virtuel et les services attendus | Disques, root, systemd, GRUB, SELinux, NetworkManager, firewalld et disponibilité depuis le pair. |
| Post-reboot | Même instance et boot distinct | Montages, swap, journaux précédent/courant, services, DNS, synchronisation et politiques persistantes. |
| Manuel | Présence requise au clavier ou à la console | Cible sélectionnée, récupération, arrêt complet, restauration snapshot, procédure interactive et comportement utilisateur. |

## Recette d’un scénario

1. Relever version RHEL, noyau, version VirtualBox, firmware, VM, profil réseau, snapshot initial et rôles de disques. Pour les preuves publiées, conserver des alias fictifs et une référence au snapshot.
2. Vérifier le prérequis, conserver les témoins utiles, puis exécuter `setup.sh` lorsque le projet en fournit un. Confirmer que le travail évalué reste à faire.
3. Réaliser les tâches manuellement. Exécuter le validateur et conserver les résultats par assertion. Comparer l’état courant, l’état déclaré, l’accessibilité depuis le pair et le comportement sous les identités cibles.
4. Depuis un état maîtrisé, introduire une configuration erronée bornée et vérifiable. Rejouer le test correspondant, vérifier son échec, corriger ou restaurer, puis rejouer le cas nominal.
5. Pour une tâche durable, conserver l’identifiant du boot dans les preuves du correcteur et redémarrer la VM normalement. Après démarrage, confirmer que `/proc/sys/kernel/random/boot_id` a changé et que la cible attendue est atteinte. Vérifier les résultats sans réexécuter la préparation ni démarrer manuellement les services évalués.
6. Consigner ce qui requiert la console ou une observation manuelle. Restaurer l’état du lab après collecte et vérifier les témoins de restauration.

### Assertions attendues

- Services et pare-feu. Tester l’état annoncé, l’écoute prévue, une requête qui aboutit et la restriction attendue depuis un pair contrôlé.
- Stockage. Tester identité et taille de la source, type, options, état monté, lectures/écritures témoins et intégrité des données. Distinguer taille du LV et taille du système de fichiers.
- Identités. Exécuter les essais d’accès sous les identités concernées. Recréer une session après un changement de groupes. Appliquer le refus attendu comme assertion.
- SELinux. Relever le mode courant, l’état prévu au prochain boot, les contextes et règles persistantes, et la réponse du service en enforcing.
- Planification. Mesurer un déclenchement dans une fenêtre bornée à partir d’un marqueur du scénario. Vérifier cron, timer et tâche ponctuelle selon leurs règles propres.
- Journaux. Rechercher un événement repérable dans le boot où il a été émis. Consigner le nouveau boot et le résultat de la consultation de l’ancien.

### Format minimal du rapport

Pour chaque preuve, relever date, version ou commit du dépôt, lot, projet ou examen et identifiant d’objectif. Inclure contexte de VM, commandes ou gestes effectués, statut, code retour si pertinent, extrait anonymisé, limites et résultat du contre-test. Ajouter les identifiants de boot avant et après quand la preuve porte sur la persistance. Indiquer « non exécuté » avec le motif si le matériel ou la VM manque. Conserver les preuves brutes dans un emplacement local ignoré et publier les extraits relus.
