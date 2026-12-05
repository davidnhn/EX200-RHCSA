# Lot 3 — RPM, Flatpak et Bash

Livraison du 5 décembre 2026 à partir du lot 2.1 (`2ade7b3`). Les cinq projets comportent un guidé, un autonome avec ses données, un challenge chronométré, des indices, deux incidents, un corrigé et un manifeste de preuves. [Catalogue](../projects/README.md)

| Projet | Objectifs | État | Périmètre livré |
| --- | --- | --- | --- |
| [P06](../projects/P06-rpm-package-administration/README.md) | D02.02 | Partiel | Administration RPM et DNF. Inventaire, NEVRA, propriétaire, fichiers, versions, intégrité, historique et dépendances. |
| [P07](../projects/P07-rpm-repository/README.md) | D02.01, D07.05 | Partiel | Dépôts signés sur DVD, fichier et HTTP interne, interrogation DNF à cache vierge, atelier CDN distinct. |
| [P08](../projects/P08-flatpak/README.md) | D02.03, D02.04 | Partiel | Remotes signés et CLI autonome, deux générations, portées utilisateur/système et branche de runtime. |
| [P09](../projects/P09-bash-scripting/README.md) | D03.01–D03.03 | Implémenté | Scripts d’inventaire et de file, conditions, boucles et paramètres vérifiés sur fixtures. |
| [P10](../projects/P10-admin-toolkit/README.md) | D03.04 | Implémenté | Audit en lecture seule et rapports, contrats de parsing testés avec des sorties simulées. La sonde du pair réel reste en attente. |

Le registre compte 12 objectifs implémentés, 15 partiels, 35 planifiés et zéro marqué `rhel10_verified`. Il conserve les attributions acceptées au lot 2.1. [Matrice](../docs/objectives-matrix.md)

## Contrôles et observations

| Contexte | Vérification | Résultat observé |
| --- | --- | --- |
| Windows et WSL Ubuntu 24.04 | Registres, manifestes, matrice et catalogue, liens, YAML et tests Python | PASS. |
| WSL Ubuntu 24.04 | ShellCheck, shfmt, Bats pour les garde-fous et l’intégration | PASS. 54 scripts analysés et 25 tests Bats réussis, dont huit nouveaux. |
| WSL Ubuntu 24.04, RPM 4.18.2 et createrepo_c 0.17.3 | Construction des trois canaux, signature du bundle, lecture de la configuration et de la documentation du RPM, signature et dépendance | PASS. Le RPM signé est accepté dans une base de clés isolée. `rpm -qpR` retourne `ex200-alpha-common = 0:2.0-1`. Une troncature du paquet est refusée par `rpmkeys --checksig`. |
| WSL Ubuntu 24.04, Flatpak 1.14.6 et OSTree 2024.5 | Construction et signature de trois remotes, import de la clé, catalogue d’applications et ref du runtime | PASS. L’empreinte OSTree lue correspond à la clé publique. `remote-ls` renvoie les trois applications et `runtime/org.example.Ex200.Platform/x86_64/1`. |
| WSL, client Flatpak vierge et remote incomplet | Dépendance absente | Échec attendu observé. Flatpak indique que `org.example.Ex200.Platform/x86_64/1` est introuvable. |
| WSL, client Flatpak vierge et remote complet | Déploiement d’une application | FAIL dans cet environnement. Flatpak localise le runtime, puis retourne `Could not connect: No such file or directory`. Une session D-Bus et un répertoire d’exécution privé ne suffisent pas. Lancement, mise à jour et suppression restent à rejouer. |
| Invités RHEL 10 | DNF avec cache vierge, transaction et paquet manquant, remontage DVD, Flatpak système/utilisateur, sonde P10 réelle, changements de boot et restauration | NOT_TESTED. |
| CDN Red Hat | Enregistrement, accès aux dépôts et transaction dans une séance connectée | NOT_TESTED. Souscription, accès temporaire et invité RHEL requis. |

Les contrôles automatisés exercent les états nominal et d’erreur. Le test de transport utilise GnuPG et vérifie aussi le refus d’une empreinte différente et d’un contenu inattendu. Les tests Bash font échouer un rapport incomplet ou modifié et distinguent la dérive d’un format d’entrée invalide. Les références aux tests exécutables figurent dans les manifestes. [Contrôles du dépôt](../tests/README.md)

## Anomalies corrigées pendant la construction

- L’export Flatpak a exigé les répertoires `files/` du runtime et `export/` de l’application. Les constructeurs les créent avant l’export signé, puis vérifient la liste des références.
- La signature RPM utilise explicitement le binaire GnuPG choisi afin que RPM le trouve aussi pendant un essai d’outillage extrait.
- Le validateur Flatpak reconnaît l’empreinte de 40 chiffres hexadécimaux que la sortie réelle d’OSTree imprime après `Key:`. Les tests couvrent une empreinte incorrecte et un trousseau contenant plusieurs clés.

## Recette RHEL 10 restante

L’inspection VirtualBox 7.2.0 a trouvé `EX200-server01` et `EX200-server02` éteintes, avec 2 Gio chacune, le réseau interne `rhcsa-lab` et leurs lecteurs SATA optiques vides. Aucun média ISO RHEL 10 correspondant dans le registre VirtualBox, à la racine du dépôt ou dans Téléchargements. Le relevé du poste indiquait 0,98 Gio de RAM libre et 116,18 Gio de disque libre. La compatibilité CPU, la mémoire utilisable et les dépendances minimales restent à confirmer par la qualification. L’inspection n’a modifié aucune VM.

1. Récupérer l’ISO DVD officielle et son empreinte en dehors du dépôt. Sur le poste, libérer la mémoire requise avant d’allumer les invités. Monter le média uniquement dans les deux VM EX200 désignées, installer et qualifier le réseau, les comptes, les services et les snapshots selon le protocole. [Qualification RHEL 10](../docs/qualification-rhel10.md)
2. Construire et importer les dépôts après qualification. Capturer les versions réelles de `rpm`, `dnf`, `flatpak` et `ostree`, puis contrôler les options sur les binaires installés. Rejouer les transactions en l’absence de NAT dans un état vierge, vérifier signatures et dépendances, et conserver les contre-tests de cache ou de portée. [Construction et recette hors ligne](../infrastructure/repositories/README.md)
3. Exécuter P00 à P08 avec leurs validations de persistance et restaurer les snapshots. Sur P10, confronter le rapport aux commandes réelles, puis exécuter la sonde depuis le pair prévu. Consigner les observations manuelles et les codes retour selon les identifiants des manifestes. [Protocole de preuves](../docs/vm-validation.md)
4. Effectuer l’atelier CDN dans une fenêtre connectée autorisée. Garder hors du dépôt les identifiants, les certificats, les clés privées et les paquets RHEL soumis à restriction. Revenir au réseau interne après la séance. [Atelier P07](../projects/P07-rpm-repository/03-guided-lab.md)

La revue indépendante du lot 3 précède le lancement du lot 4. [Workflow GitHub Actions](https://github.com/davidnhn/EX200-RHCSA/actions/workflows/curriculum.yml)
