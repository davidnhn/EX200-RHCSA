# Instructions pour EX200-RHCSA

## Périmètre et référentiel

- Développer en français pour une personne expérimentée en DevOps et réseaux. Garder les noms de fichiers, fonctions, variables et commandes selon les conventions Linux.
- Utiliser la [fiche publique EX200](https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam) comme référence et les [manuels RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10) pour la mise en œuvre. Consigner la date et les écarts si la fiche change.
- Conserver les identifiants D01.01–D10.08. Le [registre des objectifs](progress/objectives.csv) porte les correspondances centrales. Ajouter à chaque projet ou examen les renvois vers les exercices, tests et preuves dans son `objectives.yaml`. Générer les vues avec `python3 scripts/check-curriculum.py --write`.
- Couvrir RPM, Flatpak et les trois modes de planification. Présenter Podman, Skopeo, Containerfile, ACL et techniques complémentaires selon leur rôle dans le parcours. Utiliser uniquement des sujets originaux construits à partir des objectifs publics.
- Respecter les lots et leurs dépendances dans [ROADMAP.md](ROADMAP.md). Inspecter les fichiers et l’historique disponibles avant modification. Préserver les travaux existants et grouper les commits par résultat vérifiable.

## Contrat pédagogique

- Chaque projet doit contenir `README.md`, `01-theory.md`, `02-command-reference.md`, `03-guided-lab.md`, `04-independent-lab.md`, `05-troubleshooting.md`, `06-knowledge-check.md`, `07-exam-checklist.md`, `objectives.yaml` et les dossiers `configs/`, `scripts/`, `solutions/`, `fixtures/`, `tests/`.
- Préciser le contexte professionnel, la durée indicative, les prérequis, les VM, l’état initial, les critères et les objectifs officiels. Expliquer le mécanisme Linux et le raisonnement. Utiliser Markdown lisible sur GitHub et Obsidian, avec Mermaid lorsque les dépendances deviennent plus claires.
- Livrer un guidé, un exercice autonome avec ses propres données, un challenge chronométré avec un point de départ indépendant, deux incidents lorsque le périmètre s’y prête, cinq à dix questions et une checklist. Les énoncés décrivent les états attendus et les contraintes. Séparer les indices facultatifs et les corrigés, et commenter aussi les blocs des guidés et des solutions.
- Pour chaque commande importante, documenter syntaxe, options, arguments, prérequis, privilèges, états ou fichiers modifiés, effets, sortie attendue, diagnostic, vérification, persistance, risques, alternatives pertinentes et pages de manuel. Expliquer les conséquences avant une commande destructrice.
- Pour chaque incident, donner dans l’énoncé le symptôme et les éléments observables. Détailler dans le corrigé les indices, le diagnostic, la cause racine, la correction, la validation et la prévention.
- Commenter le pourquoi dans les scripts et configs (Bash, systemd, NetworkManager, DNF, SSH, SELinux, fstab). Réserver `setup.sh`, `inject-fault.sh` et `reset.sh` à la préparation, à l’injection et à la restauration. Le setup laisse les compétences évaluées à l’apprenant. Ajouter un mode dry-run lorsque pertinent et protéger les actions réexécutées.

## Sécurité du laboratoire

- Exécuter les exercices système sur des VM de lab RHEL 10. Les outils de l’hôte servent uniquement à l’hyperviseur, à l’édition et à la validation statique. Exclure les chemins de l’hôte, les systèmes WSL et l’infrastructure externe des cibles d’exercice.
- Exiger pour une mutation privilégiée une cible explicite, l’inventaire de l’instance, des contrôles du système et de la virtualisation et un identifiant de lab protégé. Échouer avant toute modification en cas d’identité ambiguë. Vérifier à nouveau l’identité au plus près d’une opération irréversible.
- Pour un disque, demander une référence persistante fournie par l’opérateur et comparer au contrôleur, à l’identité, à la capacité et au rôle inventoriés. Vérifier périphérique parent et enfants, montages, signatures, swap, PV/VG, holders et dépendances device-mapper, ainsi que l’ensemble des périphériques du système. Refuser une découverte automatiquement destructive et tout nom de noyau supposé libre.
- Garder la console et un snapshot à froid restaurable pour GRUB, récupération, fstab volontairement incorrect, modifications réseau qui coupent l’accès et stockage destructif. Éviter les scripts de récupération génériques et les injections à effets externes.
- Garder SELinux en enforcing dans l’état nominal. Limiter les essais permissifs à un objectif explicite sur une VM isolée, avec retour contrôlé à enforcing et vérification. Corriger la cause d’un refus plutôt que de supprimer la protection.
- Employer des données fictives et des domaines de test. Utiliser uniquement des clés de lab dédiées. Garder secrets, clés privées, jetons, identifiants de souscription, ISO, sauvegardes et preuves brutes hors de Git. Relire les données collectées avant de les committer.

## Vérification et suivi

- `validate.sh` constate l’état effectif et renvoie un code distinct pour les échecs. Un contrôle peut effectuer une sonde bornée prévue par le scénario, sans modifier la configuration, sans montée en privilèges implicite et sans laisser de fixture. Documenter les droits nécessaires.
- Distinguer runtime, état déclaré et résultat après un vrai reboot. Associer un validateur aux tâches persistantes et comparer les deux boot IDs sur la même identité de lab et le même UUID DMI. Documenter les preuves des actions ponctuelles.
- Attribuer des identifiants stables aux exercices, incidents, assertions et observations. Les manifestes séparent les tests exécutables des observations manuelles et des preuves observées sur RHEL 10. Un contrôle omis rend NOT_TESTED. Une affirmation de réussite exige des résultats explicites.
- Vérifier les réponses de service depuis le pair prévu, les accès avec les identités cibles, le stockage par source/type/options/capacité et les contextes, règles et comportements SELinux en enforcing. Démontrer avec un cas négatif que chaque assertion importante peut échouer.
- Suivre le [protocole de preuves](docs/vm-validation.md). Utiliser ShellCheck, shfmt, Bats et les contrôles YAML, Markdown, sûreté et couverture dès qu’il existe des artefacts concernés. Garder les preuves unitaires, statiques, intégration, VM RHEL 10, post-reboot et manuelles identifiables dans les rapports.
- Les examens complets durent 180 minutes selon le format retenu pour le lab et couvrent chacun dix domaines. Chaque examen totalise 300 points, fonctionne en réseau interne avec dépendances locales et documentation système, et dispose d’une correction isolée, d’un rapport par critère et de tests de persistance.
- Clore chaque lot avec un rapport des fichiers, objectifs mis en œuvre ou restants, tests réellement exécutés, résultats, limites, anomalies, corrections et opérations manuelles. Les contrôles CI Linux génériques attestent uniquement ce qu’ils ont exécuté. Associer toute couverture VM déclarée à une preuve RHEL 10 reproductible.
