# Feuille de route

| Lot | Périmètre | Critère de sortie | État |
| --- | --- | --- | --- |
| 1 | Audit EX200, matrice exhaustive, architecture, structure et AGENTS.md | Références officielles datées, 62 attributions, catalogues et contrôles statiques | Livré |
| 2 | Infrastructure, P00 à P05 | Quatre VM provisionnées, premier parcours livré, contrôles et recette du socle documentés. Les preuves RHEL 10 restent à produire après installation. | Artefacts livrés, qualification P00 en attente |
| 2.1 | Audit et corrections P00 à P05 | Scénarios différenciés, contrôles de garde renforcés, preuves traçables et premier pair prêt à qualifier. | Livré pour revue, recette RHEL 10 en attente |
| 3 | P06 à P10 | RPM, Flatpak hors ligne et scripts évalués sur des fixtures répétables. Atelier CDN distinct disponible quand la souscription le permet. | Conception revue, recette RHEL 10 en attente |
| 4 | P11 à P16 | Processus, journaux, services, GRUB, planification et synchronisation contrôlés avec reprises en VM. | Conception revue, recette RHEL 10 en attente |
| 5 | P17 à P20 | Stockage identifié, données témoins préservées, NFS et autofs testés depuis le client. | Conception revue, qualification des médias et recettes RHEL 10 en attente |
| 6 | P21 à P25 | Réseau double pile, SSH, firewalld et SELinux évalués depuis des pairs isolés. Incidents transversaux documentés. | Artefacts livrés pour revue, recettes RHEL 10 en attente |
| 7 | EX01 à EX08 | Huit sujets indépendants et bilingues, 300 points chacun, quatre simulations complètes de 180 minutes, notation commune et résultats séparés par critère. | Artefacts livrés pour revue, recettes RHEL 10 en attente |
| 8 | Audit transversal | 62 objectifs, 26 projets et 221 critères relus. Correcteur, recettes et garde-fous consolidés. | Livré pour revue indépendante |
| 9 | Validation réelle sur VM RHEL 10 | Exécutions nominales et négatives, redémarrages et restaurations consignés, anomalies corrigées puis rejouées. | Après revue indépendante du lot 8 et disponibilité du DVD |

Réaliser les contrôles disponibles dans chaque lot. Accumuler les premières preuves VM dès qu’une fonctionnalité peut être essayée. Le lot 9 rejoue les parcours sur le socle qualifié et clôt les validations restantes.

## Structure de livraison

```text
EX200-RHCSA/
├── README.md, AGENTS.md, ROADMAP.md, CHANGELOG.md
├── docs/                         # Référentiel, guides, audit et validation
├── progress/                     # Registres objectifs, projets et examens
├── infrastructure/
│   ├── inventories/             # Exemple suivi, inventaire réel local
│   ├── virtualbox/              # Procédures de création du lot 2
│   ├── repositories/            # Construction des dépôts des lots 2 et 3
│   ├── fixtures/                # Données reproductibles des services
│   ├── scripts/                 # Préparation et contrôles partagés
│   └── snapshots/               # Recettes et inventaire de la chaîne
├── projects/                    # Catalogue, puis P00 à P25 par lot
├── mock-exams/                  # Catalogue, puis exam-01 à exam-08
├── scripts/                     # Contrôle des registres, puis outillage
├── tests/                       # unit/, integration/, safety/ avec leurs suites
├── reports/                     # Rapports de lot et liens vers preuves relues
└── .github/workflows/           # Contrôle statique, puis suites de tests
```

Chaque dossier d’examen contient deux énoncés, une topologie, l’état initial réservé, les objectifs, le barème, les fixtures et les configurations, les scripts de préparation et de contrôle, le corrigé et les tests. Les contrats, le moteur et les recettes communes sont regroupés sous [mock-exams](mock-exams/README.md). Les registres [projets](progress/projects.csv) et [examens](progress/exams.csv) donnent les chemins complets.

## Structure d’un projet

```text
Pxx-name/
├── README.md
├── 01-theory.md
├── 02-command-reference.md
├── 03-guided-lab.md
├── 04-independent-lab.md
├── 05-troubleshooting.md
├── 06-knowledge-check.md
├── 07-exam-checklist.md
├── 08-challenge.md
├── hints.md
├── objectives.yaml
├── configs/
├── fixtures/
├── scripts/
│   ├── setup.sh
│   ├── validate.sh
│   ├── validate-after-reboot.sh
│   ├── inject-fault.sh
│   └── reset.sh
├── solutions/
└── tests/
```

Les scripts listés s’appliquent selon les besoins du projet. Les exigences de conception des exercices, de sûreté et de preuve sont détaillées dans [AGENTS.md](AGENTS.md). Le [contrôle du parcours](tests/README.md) vérifie la cohérence des registres, des manifestes et des preuves référencées.
