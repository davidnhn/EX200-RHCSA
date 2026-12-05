# Rapport du lot 2

5 décembre 2026. Lot démarré depuis le commit `367e4e1`, sur la branche `master` du dépôt public `davidnhn/EX200-RHCSA`.

## Livrables et couverture

| Zone | Fichiers et résultats |
| --- | --- |
| P00 | Dossier pédagogique, inventaire et configurations de services, procédures de contrôle réseau, stockage, snapshots et persistance. `infrastructure/virtualbox/provision.py` crée les quatre définitions. |
| P01–P05 | Théorie, références, exercices guidés, deux autonomes par projet, incidents, corrections, fixtures et validateurs. Les projets identifient les opérations à observer manuellement. |
| Qualité | Bibliothèque Bash dans `infrastructure/scripts/lib/`, contrôle des artefacts et des preuves, tests Python et Bats, workflow GitHub Actions et recettes de tests VM. |
| Suivi | Matrice et catalogues régénérés, compteurs de couverture mis à jour, modèle de suivi individuel sous `progress/learner/`. |

Les **18 objectifs implémentés** couvrent D01.01–D01.11, D04.10, D06.05, D09.01–D09.04 et D10.02. Les 44 autres objectifs restent planifiés. Le statut `implemented` reflète les artefacts vérifiés. Les 62 lignes restent sans statut `rhel10_verified`. P00 reste partiel tant que les invités et leurs services ne sont pas qualifiés.

## Inspection et réalisation hôte

- Windows 11 et VirtualBox 7.2.0r170228 détectés sous le profil utilisateur. WSL2 Ubuntu 24.04 utilisé pour les contrôles Bash. WMI indique un hyperviseur actif. Les champs de virtualisation CPU exposés par WMI sont négatifs dans ce contexte. Le démarrage de RHEL et la disponibilité de x86-64-v3 dans les invités restent à constater.
- Le poste disposait d’environ 15,7 Gio de RAM totale, 1,5 Gio libres à l’inspection et 116 Gio libres sur C:. Les VDI sont dynamiques. La capacité nominale de 152 Gio et la croissance des snapshots nécessitent un suivi de l’espace réellement consommé.
- VirtualBox contenait déjà une VM appelée `infra01` et plusieurs VM hors périmètre. Les quatre nouvelles définitions ont reçu le préfixe `EX200-`. Les machines existantes ont été préservées.
- Le provisionneur a créé `EX200-infra01`, `EX200-server01`, `EX200-server02` et `EX200-exam01`. L’inspection VirtualBox confirme 2 vCPU et 2 Gio par VM, EFI64, SATA selon l’inventaire, lecteurs optiques vides, une seule carte interne et les réseaux `rhcsa-lab` et `rhcsa-exam`. La seconde exécution a reconnu les quatre définitions.
- Une bascule à froid des deux VM de soutien vers `rhcsa-exam`, puis le retour vers `rhcsa-lab`, a été vérifiée dans VirtualBox. Les capacités des huit VDI ont été relues, avec quatre disques de 30 Gio et quatre de 8 Gio.
- Aucune ISO RHEL 10 n’a été trouvée parmi les médias VirtualBox ni dans les dossiers locaux inspectés. L’association ISO, l’installation et la souscription restent ouvertes. Les quatre VM étaient éteintes à la fin de l’inspection.

## Validation et limites

| Environnement | Contrôles réalisés | Résultat |
| --- | --- | --- |
| Windows 11 | Provisionnement VirtualBox, nouvelle exécution en lecture seule et bascule des réseaux internes | Quatre VM créées, état stable au second passage, profils vérifiés et restaurés. |
| Windows, Python 3.12 | Génération puis comparaison des vues, artefacts par objectif, modèle individuel, liens relatifs et chargement de huit YAML | Registres cohérents, 62 lignes, 18 implémentées et aucune preuve RHEL 10 déclarée. |
| Windows, Python 3.12 | `python -m unittest discover -s tests/unit` | 16 tests réussis, avec refus des déclarations et chemins incohérents, des preuves manquantes, des collisions de VM et d’une ISO d’empreinte erronée. |
| Ubuntu 24.04 WSL2 | ShellCheck 0.9.0, shfmt 3.8.0, Bats 1.10.0 avec outils dépaquetés dans `local/qa/` | Analyse et format conformes. 10 tests Bats réussis, sept de garde et trois cas d’intégration locaux sur P01–P03. |
| GitHub Actions | Workflow de couverture, tests Python, YAML, Bash et Bats configuré pour la publication | Résultat distant à constater dans les [exécutions du workflow](https://github.com/davidnhn/EX200-RHCSA/actions/workflows/curriculum.yml). |
| VM RHEL 10 | Recette P00–P05, tests inter-VM, commandes privilégiées, snapshots restaurés et post-reboot | À réaliser après installation de RHEL et contrôle de l’ISO. |

Le contre-test Markdown a conduit à ignorer les expressions régulières écrites en code inline lors de l’analyse des liens. Les avertissements ShellCheck ont été corrigés. Le test bzip2 a réussi après ajout du binaire parmi les dépendances de test. Les deux états de réseau ont été observés côté VirtualBox. La connectivité invitée, l’absence de route externe et DNS, NTP, NFS, HTTP et SSH restent à vérifier depuis les invités.

## Opérations manuelles restantes

1. Obtenir l’ISO officielle RHEL 10 x86_64 et son SHA-256, l’attacher au moyen du [provisionneur](../infrastructure/virtualbox/README.md), puis installer RHEL sur les disques système de 30 Gio. Libérer assez de RAM pour démarrer chaque invité.
2. Activer la souscription si nécessaire, depuis l’accès Red Hat. Retirer NAT avant les snapshots isolés. Vérifier depuis les invités x86-64-v3, DMI, identifiants des disques, réseau, services et absence de passerelle. Prendre puis éprouver les snapshots.
3. Exécuter P00–P05 sur RHEL 10, y compris les tests inter-VM, les droits par identité, les refus et les redémarrages. Consigner les preuves avant tout changement de statut.

Les contenus publiables de ce lot sont des textes, scripts, configurations d’exemple et données fictives produits pour ce parcours. Les références externes sont des liens. Les ISO, médias, inventaires réels, secrets, clés et résultats d’abonnement restent dans les espaces locaux. La qualification de Flatpak et des transactions RPM reste prévue au lot 3.
