# Préparation RHCSA EX200 sur RHEL 10

Parcours francophone d’administration système pour un profil DevOps ou réseau. Le programme prévoit un projet de mise en place, 25 projets pratiques et huit examens blancs. Les exercices partent de situations de travail et vérifient les résultats sur des VM RHEL 10, y compris après redémarrage quand la tâche exige de la persistance.

**État du dépôt.** Les 62 objectifs sont cartographiés. Après le lot 5, 12 sont implémentés, 39 partiels et 11 planifiés. Les exercices GPT, LVM, montages, swap et NFS/autofs sont disponibles. La qualification des VM et des médias d’exercice, les recettes RHEL 10 et l’atelier CDN restent en attente. [Rapport du lot 5](reports/lot-05.md)

## Préparer le laboratoire

1. Lire l’[architecture](docs/architecture.md) pour dimensionner le poste et repérer le mode réseau et les supports nécessaires. Le plan de référence utilise VirtualBox sous Windows, avec WSL Ubuntu comme poste d’édition facultatif.
2. Récupérer hors du dépôt l’ISO complète de RHEL 10 auprès de Red Hat. Relever son empreinte, sa version et son architecture, puis [qualifier server01 et server02](docs/qualification-rhel10.md). [Téléchargement RHEL](https://developers.redhat.com/products/rhel/download)
3. Suivre le [catalogue](projects/README.md) et ses prérequis. Après le prévol de P00, prendre un snapshot à froid avant chaque exercice sensible et vérifier la paire de machines et les disques désignés dans l’inventaire.
4. Avant P17 à P19, suivre la [qualification de stockage](docs/storage-qualification.md) et enregistrer les deux médias, leur état et une restauration exercée dans l’inventaire privé.

La documentation Markdown se lit sur GitHub ou en ouvrant le dossier comme coffre Obsidian. À la racine, exécuter `python scripts/check-curriculum.py` sous Windows ou `python3 scripts/check-curriculum.py` sous Linux avec Python 3.10+ et PyYAML. [Contrôles du dépôt](tests/README.md)

## Parcours

| Projets | Compétences | Progression |
| --- | --- | --- |
| P00 | Préparer VM, inventaire, services et snapshots | Prérequis commun |
| P01–P05 | Shell, fichiers, transferts, comptes et permissions | Exercices fondamentaux en VM |
| P06–P10 | RPM, DNF, Flatpak et Bash | Transactions puis automatisation de contrôles |
| P11–P16 | Processus, systemd, journaux, boot, planification et NTP | Administration et récupération |
| P17–P20 | GPT, systèmes de fichiers, LVM, swap, montages et NFS | Préservation des données et persistance |
| P21–P25 | Double pile, accès réseau, SELinux et résolution d’incidents | Vérifications depuis les pairs et synthèse |
| EX01–EX08 | Quatre examens thématiques et quatre simulations complètes | Séances isolées avec 300 points par sujet |

## Documentation

- [Programme officiel vérifié](docs/official-objectives.md), [matrice des objectifs](docs/objectives-matrix.md) et [écarts avec RHEL 9](docs/rhel9-vs-rhel10.md).
- [Priorités de révision](docs/priorities.md), [référence de commandes](docs/command-reference.md), [démarche de dépannage](docs/troubleshooting-guide.md) et [glossaire](docs/glossary.md).
- [Catalogue des examens](mock-exams/README.md), [stratégie d’examen blanc](docs/exam-strategy.md) et [protocole de validation sur VM](docs/vm-validation.md).
- [Feuille de route](ROADMAP.md), [audit initial du cahier des charges](docs/specification-audit.md), [rapport du lot 1](reports/lot-01.md) et [règles de contribution](AGENTS.md).
- [Modèle de suivi individuel](progress/learner/README.md) pour consigner pratique, temps et niveau de maîtrise par objectif.
