# Lot 4 — Exploitation et reprise

Livraison du 6 décembre 2026 à partir de `cf4754d`, après la revue du lot 3. Les guides, jeux, solutions, validateurs et observations sont liés dans les six manifestes de projet. Le registre compte 12 objectifs implémentés, 29 partiels et 21 planifiés. Aucun objectif n’a encore de preuve `rhel10_verified`. [Matrice des objectifs](../docs/objectives-matrix.md)

| Projet | Objectifs | Livrable et recette restante |
| --- | --- | --- |
| P11 | D04.04–D04.06 | Charges bornées, identité de processus et signaux par pidfd, mesure NI et profil TuneD. Observer les charges, les arrêts et le profil dans l’invité. |
| P12 | D04.09, D07.02 | Oneshot et service HTTP sous compte dédié. Observer arrêt, reprise automatique et réponse du pair avec SELinux enforcing. |
| P13 | D04.07–D04.08 | Témoin journalisé par boot, unité et priorité. Relire le témoin depuis un nouveau démarrage. |
| P14 | D04.01–D04.03, D07.03, D07.06 | Cinq parcours de console, dont récupération d’un compte fictif et contrôle de l’entrée noyau. Vérifier l’arrêt, le boot ponctuel, le compte restauré, les contextes et le démarrage durable. |
| P15 | D07.01 | Trois mécanismes de planification et témoins avec provenance et fenêtre. Exécuter at, cron et les deux types de timer, puis observer la reprise et le rattrapage calendaire. |
| P16 | D07.04 | Source Chrony de lab, validation de la sélection effective et de la correction. Rejouer acquisition, perte de source et reprise sur les deux invités. |

Ces 14 objectifs restent partiels. Les entrées de persistance recoupent les preuves du même lab et du même DMI avec deux boot IDs, puis relisent l’état. Le mode temporaire, la récupération du compte et la restauration des snapshots exigent en plus une observation de la console. [Protocole des preuves](../docs/vm-validation.md)

## Résultats observés

| Environnement | Contrôle | Résultat |
| --- | --- | --- |
| Windows et outils du dépôt | Registres, YAML, Markdown et suite Python | PASS. 22 tests Python, 19 fichiers YAML et vues générées pour 62 objectifs, 26 projets et 8 examens. |
| WSL Ubuntu 24.04 | ShellCheck, shfmt, Bats | PASS. 71 scripts analysés et 33 tests Bats réussis. Les huit nouveaux cas couvrent P11 à P16, les garde-fous et le rejet de réponses limitées aux jeux statiques de P09/P10. |
| WSL, boucle locale | Réponse du serveur pédagogique de P12 | PASS. Une vraie requête reçoit 503 sans préparation, 200 avec le témoin et 404 hors du point de santé. |
| WSL, analyse d’unités | Vérification des deux unités P12 et du service et timer P15, puis calendriers UTC | PASS en analyse statique. Les échéances aux secondes 20 et 45 sont calculées. Le premier passage a signalé `nobody` et les modes du montage Windows. Les unités P12 utilisent désormais un compte de service dédié et les fichiers d’unité sont analysés après copie en 0644 sur le système de fichiers Linux. |
| VM EX200 | Cycle de vie réel de TuneD, systemd, journald, GRUB, at/cron/timers et Chrony | NOT_TESTED. Aucun invité RHEL 10 n’a été démarré. |
| VM EX200 | Transactions DNF à caches vierges, chaîne Flatpak complète et CDN | NOT_TESTED. Observations du lot 3 conservées et recettes précisées. |

Sous WSL, le contrôle du processus lit `/proc` et exerce le refus d’une identité différente. Les sorties journald et Chrony et les traces planifiées sont des cas de test. L’identification de processus, la sélection d’une source et les preuves post-reboot des exercices seront observées dans les invités. [Suites](../tests/README.md)

## Corrections résiduelles du lot 3

- Flatpak. Le dossier de diagnostic relève l’erreur `Could not connect: No such file or directory`, le moment du déploiement et l’avertissement WSLg. Un deuxième essai avec D-Bus et un XDG_RUNTIME_DIR privé avait échoué de la même façon. La cause reste à identifier. La recette RHEL couvre les deux portées et trois refus distincts, avec GPG, SELinux et sandbox actifs. P08 reste partiel. [Diagnostic Flatpak](../projects/P08-flatpak/tests/diagnostic-deployment.md)
- RPM et DNF. La recette isole caches et bases RPM. Elle consigne les NEVRA avant et après installation, mise à jour et suppression, vérifie les contenus et contrôle qu’une dépendance absente ne laisse pas un paquet partiel. Les paquets de séance contiennent des données. Observer la lecture du témoin en plus de la transaction. L’atelier CDN reste en attente. [Recette des dépôts](../infrastructure/repositories/README.md)
- Bash. P09 et P10 ajoutent des cas à graines reproductibles, avec variations de seuils, arguments, espaces, valeurs limites, données d’audit, doublons et ordre. Les tests reproduisent l’échec d’une solution limitée à l’exemple. Le lanceur non privilégié limite la durée et stabilise l’environnement. Les permissions de l’UID restent applicables à tout le processus. [Contrôles du dépôt](../tests/README.md)

## Qualification et opérations manuelles

VirtualBox 7.2.0r170228 indique `EX200-server01` et `EX200-server02` éteintes, en EFI, avec 2 vCPU et 2 Gio chacune, une carte interne `rhcsa-lab` et le lecteur optique SATA 3 vide. Aucun DVD RHEL 10 n’a été trouvé dans le registre VirtualBox, à la racine du dépôt ou dans Téléchargements. Le poste disposait de 15,73 Gio de RAM totale, 0,82 Gio libre et 115,45 Gio de disque libre sur C:. Aucun réglage de l’hyperviseur ou des invités n’a été changé.

1. Obtenir l’ISO DVD RHEL 10 x86_64 et son SHA-256 officiel hors dépôt. Relire les ressources et les invités en cours, puis libérer la mémoire requise avant une installation. Les 2 Gio configurés dépassent le minimum DVD invité de 1,5 Gio. Commencer par une seule VM, avec marge pour Windows et les VM RHCE en service. [Qualification RHEL 10](../docs/qualification-rhel10.md)
2. Attacher le DVD vérifié à la VM nommée, installer en console, vérifier x86-64-v3 et qualifier le réseau interne, les identités, les services et les snapshots. Préparer infra01 et le second invité pour les recettes entre pairs, puis reprendre P00 à P08.
3. Capturer les versions installées des outils avant les recettes P11–P16. Rejouer les cas nominaux et négatifs avec les snapshots prévus, effectuer les deux contrôles de boot et relever ce qui requiert la console. Pour les preuves post-reboot, préserver le même DMI et les marqueurs du premier démarrage.
4. Réserver l’atelier CDN à une séance connectée autorisée. Garder les certificats, les identifiants, les supports RHEL et les sorties sensibles hors du dépôt public.

La revue indépendante du lot 4 précède le lancement du lot 5. [Workflow GitHub Actions](https://github.com/davidnhn/EX200-RHCSA/actions/workflows/curriculum.yml)
