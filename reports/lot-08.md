# Lot 8 · Audit transversal EX200-RHCSA

## Périmètre et référentiel

Revue des 26 projets P00–P25, des huit sujets bilingues et des 221 critères à partir du dépôt accepté au commit `eb1443cd958a26560d7d2834b06eddc4c216d7a8`. La fiche publique consultée le 6 décembre 2026 décrit un examen pratique sur RHEL 10. Les dix domaines et 62 objectifs du registre couvrent la fiche. Les durées et pondérations du dépôt relèvent de l’entraînement. [Fiche publique EX200](https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam)

- [Relecture détaillée des 62 objectifs](lot-08-objectifs.md) avec documents, gestes, tests, contrôles et limites par objectif.
- [Audit pédagogique des 26 projets](lot-08-projets.md) avec théories, syntaxe, exercices, incidents et validateurs relus.
- [Traçabilité des 221 critères](lot-08-criteres.csv) avec emplacements FR/EN, réussite, points, méthode et tests par famille.
- [Registre des constats](lot-08-constats.csv) avec gravité, reproduction, correction et état.
- [Registre des 62 recettes RHEL 10](../progress/rhel10-recettes.csv) avec rôles, prérequis, manipulations, critères d’acceptation et restauration.

## Corrections observables

Le stockage de l’examen compare les identités par critère dans les deux phases. Les témoins conservés sont mesurés sur les objets de départ et exportés à l’extérieur de la VM. La mesure de croissance recoupe le superbloc ext4 et le LV. La persistance de la swap et les entrées fstab étrangères sont contrôlées. Le prévol bloc fournit l’état et le périmètre de l’opération prévue à partir des deux seuls VDI attestés. [Protocole](../mock-exams/protocol.md)

Le moteur lie commit, version, barème, baseline, fenêtre et boots des rôles. Il rejette doublons, phase inexacte, dates divergentes et rapports initiaux contradictoires. Les résultats acquis, perdus et non évalués sont exportés avec le score hors ligne et l’atelier CDN distinct. Le candidat disposant de root peut altérer la VM. Les preuves indépendantes partent des consoles préparateur et pair. [Installation de confiance](../docs/trusted-lab-code.md)

La délégation sudo est comparée à sa liste effective entière et aux groupes. Le moteur vérifie l’origine DNF et l’intégrité dans des contrôles distincts et exige une observation intermédiaire des transactions par fichiers. Le cycle autofs exige deux lectures séparées par une expiration. Bash reçoit plusieurs graines, valeurs limites et classes d’entrées invalides sous un compte ordinaire. Une adresse incorrecte reste une divergence du candidat et ferme l’accès aux sondes actives. Les points d’entrée privilégiés des projets antérieurs utilisent aussi la copie revue.

La comparaison bilingue a supprimé le démontage redondant de la version anglaise des critères de montage EX03-C11, EX05-C20 et EX07-C20. La gestion de l’identité opérateur exige les groupes annoncés. Les versions des huit sujets ont été actualisées ensemble. Le contrôle automatique recoupe paragraphes, noms techniques, valeurs, contraintes de démontage, barèmes et plans GPT. [Catalogue](../mock-exams/README.md)

## Charge des mises en situation

Les critères locaux peuvent partager une collecte. Plusieurs critères manuels correspondent à un seul geste observé au bon moment. Les colonnes ci-dessous décrivent le volume de preuves et non la durée mesurée d’un essai.

| Sujet | Minutes indicatives | Local | Pair | Manuel hors ligne | CDN | Persistants |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EX01 | 60 | 14 | 2 | 3 | 0 | 6 |
| EX02 | 75 | 13 | 0 | 4 | 1 | 9 |
| EX03 | 90 | 11 | 0 | 6 | 0 | 9 |
| EX04 | 105 | 10 | 3 | 1 | 0 | 13 |
| EX05 | 180 | 27 | 4 | 9 | 1 | 23 |
| EX06 | 180 | 24 | 1 | 9 | 1 | 17 |
| EX07 | 180 | 23 | 2 | 11 | 1 | 18 |
| EX08 | 180 | 28 | 3 | 8 | 1 | 22 |

- EX05. Regrouper création de la topologie GPT/LVM, activation des montages et recette des témoins. Démarrer les collectes at/cron/timer pendant la préparation des accès. Garder l’arrêt propre et les gestes ponctuels dans une seule fenêtre en console.
- EX06. Capturer l’état LVM et le témoin avant la première mutation. Ordonnancer les transactions RPM selon le canal et grouper la collecte d’historique. Recueillir le boot ponctuel et le retour normal avant de chercher les événements du boot de remise.
- EX07. Tester le chemin réseau et la disponibilité locale avant de modifier les politiques. Traiter un incident par couche, tenir une chronologie commune et reprendre ensemble les deux rôles et les deux familles. La récupération se déroule sur le clone désigné.
- EX08. Faire confirmer l’état de passation et les empreintes initiaux, puis faire une seule campagne d’acceptation par rôle et par famille. Séparer NFS statique et cycle autofs. Prévoir une fenêtre après remise pour la convergence Chrony et le reboot contrôlé.

Attentes incompressibles à instrumenter en RHEL 10. Expiration autofs configurée à 30 secondes et dépendante de la libération des accès, deuxième événement cron et timer, acquisition Chrony, arrêt/démarrage et aller-retour du pair. Le redémarrage de contrôle et ses sondes se déroulent après remise. Le CDN reste hors chronomètre sur une VM distincte. Calibrer chaque sujet sur plusieurs tentatives et mesurer séparément installation, temps candidat, attente technique et correction. Les durées actuelles restent indicatives.

## Vérification et état de l’hôte

- Cohérence Python du registre, 22 tests unitaires, 44 fichiers YAML, contrôle des liens Markdown et 221 correspondances par critère.
- ShellCheck et shfmt sur 156 scripts. 64 tests Bats réussis sous Linux générique, dont huit suites de régression du lot 8. Elles couvrent notamment les transitions de statuts, la délégation excessive, la provenance DNF, la lecture autofs et les garde-fous de stockage. [Suites](../tests/integration/lot08.bats)
- Recherche des motifs de clés privées et jetons et des chemins de supports ou résultats privés parmi les fichiers indexés et dans les neuf commits précédant le lot. Aucun résultat de recherche correspondant. Le résultat porte sur les classes inspectées.
- VirtualBox 7.2.0r170228, quatre VM EX200 arrêtées, EFI et 2 Gio chacune. Les trois rôles de formation sont sur rhcsa-lab. Exam01 est sur rhcsa-exam. Les quatre lecteurs SATA 3 sont vides et aucun DVD RHEL 10 n’a été trouvé parmi les supports enregistrés et les emplacements vérifiés. Mesure ponctuelle de l’hôte de 15,73 Gio de RAM, 1,37 Gio libres et 113,82 Gio disponibles sur C:.

Les mesures documentaires et tests WSL n’attestent aucun comportement réel RHEL 10. Les VDI de server01 et exam01, les pairs, les différences de CLI et de politique, le reboot et le CDN restent à qualifier. Aucun disque ni paramètre de VM n’a été modifié. Le [recoupement technique](../docs/rhel10-notes-audit.md) documente les points à mesurer. La [qualification](../docs/qualification-rhel10.md) organise la suite après revue.
