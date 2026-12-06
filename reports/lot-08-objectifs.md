# Audit des 62 objectifs du lot 8

Les documents et points d’entrée de la colonne Sources ont été relus. Les résultats d’exercice et les limites sont décrits par objectif. Les statuts de couverture existants restent la référence. Chaque résultat réel de recette est NOT_TESTED.

## D01.01 · Accéder à un shell et saisir des commandes valides

**P01 · implemented · RHEL 10 NOT_TESTED.** P01 distingue expansion, guillemets et chemins relatifs. Les fichiers avec espaces sont réellement manipulés.

[Théorie](../projects/P01-linux-command-line/01-theory.md) · [Référence](../projects/P01-linux-command-line/02-command-reference.md) · [Guidé](../projects/P01-linux-command-line/03-guided-lab.md) · [Autonome](../projects/P01-linux-command-line/04-independent-lab.md) · [Challenge](../projects/P01-linux-command-line/08-challenge.md) · [Incidents](../projects/P01-linux-command-line/05-troubleshooting.md) · [Corrigé](../projects/P01-linux-command-line/solutions/solution.md) · [Assertions](../projects/P01-linux-command-line/scripts/validate.sh) · [Observations](../projects/P01-linux-command-line/tests/README.md)

Jeux relus P01-G01, P01-E01, P01-C01, incidents P01-I01. Assertions P01-A01, P01-A02.
Tests positifs T-P01-FILES. Tests négatifs T-P01-FILES. Observations P01-M01.
Examen EX01 EX05 EX07 · EX01-C01, EX05-C01, EX07-C01.

Nominal · Créer deux fichiers depuis la console et conserver leurs octets.
Contre-test · Choisir un nom qui commence par un tiret et constater la différence avec --.
Persistance · Sans objet pour la commande, relire les fichiers de travail si conservés. [Point d’entrée](../projects/P01-linux-command-line/scripts/validate-after-reboot.sh)

## D01.02 · Rediriger les entrées et sorties

**P02 · implemented · RHEL 10 NOT_TESTED.** P02 traite stdout et stderr séparément. P10 exploite le statut en plus du texte.

[Théorie](../projects/P02-log-analysis/01-theory.md) · [Référence](../projects/P02-log-analysis/02-command-reference.md) · [Guidé](../projects/P02-log-analysis/03-guided-lab.md) · [Autonome](../projects/P02-log-analysis/04-independent-lab.md) · [Challenge](../projects/P02-log-analysis/08-challenge.md) · [Incidents](../projects/P02-log-analysis/05-troubleshooting.md) · [Corrigé](../projects/P02-log-analysis/solutions/solution.md) · [Assertions](../projects/P02-log-analysis/scripts/validate.sh) · [Observations](../projects/P02-log-analysis/tests/README.md)

Jeux relus P02-G01, P02-E01, P02-C01, incidents P02-I02. Assertions P02-A01, P02-A02, P02-A05.
Tests positifs T-P02-REPORT. Tests négatifs T-P02-REPORT. Observations P02-M01.
Examen EX01 EX06 EX08 · EX01-C02, EX06-C01, EX08-C01.

Nominal · Capturer les deux flux et vérifier l’ordre et le code du producteur.
Contre-test · Provoquer une erreur attendue et rechercher stderr dans le fichier dédié.
Persistance · Sans objet pour la redirection, vérifier les octets du livrable. [Point d’entrée](../projects/P02-log-analysis/scripts/validate-after-reboot.sh)

## D01.03 · Analyser du texte avec grep et des expressions régulières

**P02 · implemented · RHEL 10 NOT_TESTED.** P02 exige un champ de journal, pas une simple occurrence dans un message. Le challenge ajoute des lignes ambiguës.

[Théorie](../projects/P02-log-analysis/01-theory.md) · [Référence](../projects/P02-log-analysis/02-command-reference.md) · [Guidé](../projects/P02-log-analysis/03-guided-lab.md) · [Autonome](../projects/P02-log-analysis/04-independent-lab.md) · [Challenge](../projects/P02-log-analysis/08-challenge.md) · [Incidents](../projects/P02-log-analysis/05-troubleshooting.md) · [Corrigé](../projects/P02-log-analysis/solutions/solution.md) · [Assertions](../projects/P02-log-analysis/scripts/validate.sh) · [Observations](../projects/P02-log-analysis/tests/README.md)

Jeux relus P02-G01, P02-E01, P02-C01, incidents P02-I01. Assertions P02-A01, P02-A03, P02-A04.
Tests positifs T-P02-REPORT. Tests négatifs T-P02-REPORT. Observations P02-M01.
Examen EX01 EX06 EX07 · EX01-C03, EX06-C02, EX07-C02.

Nominal · Extraire les incidents et comparer octets, ordre et nombre.
Contre-test · Faire apparaître ERROR dans la description d’une ligne INFO.
Persistance · Sans objet pour le filtre, relire le rapport. [Point d’entrée](../projects/P02-log-analysis/scripts/validate-after-reboot.sh)

## D01.04 · Ouvrir une session distante via SSH

**P03 · partial · RHEL 10 NOT_TESTED.** P03 couvre l’authentification après vérification indépendante de la clé hôte. Une connexion copiée ne prouve pas l’identité distante.

[Théorie](../projects/P03-backup-transfers/01-theory.md) · [Référence](../projects/P03-backup-transfers/02-command-reference.md) · [Guidé](../projects/P03-backup-transfers/03-guided-lab.md) · [Autonome](../projects/P03-backup-transfers/04-independent-lab.md) · [Challenge](../projects/P03-backup-transfers/08-challenge.md) · [Incidents](../projects/P03-backup-transfers/05-troubleshooting.md) · [Corrigé](../projects/P03-backup-transfers/solutions/solution.md) · [Assertions](../projects/P03-backup-transfers/scripts/validate.sh) · [Observations](../projects/P03-backup-transfers/tests/README.md)

Jeux relus P03-G01, P03-E01, P03-C01, incidents P03-I02. Assertions P03-A05, P03-A06.
Tests positifs T-P03-PIN, T-P03-PEER. Tests négatifs T-P03-PIN, T-P03-PEER. Observations P03-M01.
Examen EX01 EX05 EX08 · EX01-C04, EX05-C02, EX08-C02.

Nominal · Ouvrir une vraie session depuis le pair approuvé et relever UID et rôle.
Contre-test · Utiliser une empreinte divergente et observer le refus sans accepter la clé.
Persistance · Rejouer depuis le même pair si sshd a été modifié. [Point d’entrée](../projects/P03-backup-transfers/scripts/validate-after-reboot.sh)

## D01.05 · Se connecter et changer d’utilisateur en cible multi-utilisateur

**P04 · partial · RHEL 10 NOT_TESTED.** P04 mesure PAM, UID et cible multi-utilisateur. Une entrée passwd ne prouve pas le changement de session.

[Théorie](../projects/P04-users-groups/01-theory.md) · [Référence](../projects/P04-users-groups/02-command-reference.md) · [Guidé](../projects/P04-users-groups/03-guided-lab.md) · [Autonome](../projects/P04-users-groups/04-independent-lab.md) · [Challenge](../projects/P04-users-groups/08-challenge.md) · [Incidents](../projects/P04-users-groups/05-troubleshooting.md) · [Corrigé](../projects/P04-users-groups/solutions/solution.md) · [Assertions](../projects/P04-users-groups/scripts/validate.sh) · [Observations](../projects/P04-users-groups/tests/README.md)

Jeux relus P04-G01, P04-E01, P04-C01, incidents P04-I01. Assertions P04-A21, P04-A22.
Tests positifs observation réelle en attente. Tests négatifs observation réelle en attente. Observations P04-M02.
Examen EX01 EX06 EX07 · EX01-C05, EX06-C03, EX07-C03.

Nominal · Passer au compte fictif et relever id, shell et home.
Contre-test · Ouvrir depuis une cible ou sous un compte non demandé.
Persistance · Rejouer après démarrage ordinaire et comparer l’UID. [Point d’entrée](../projects/P04-users-groups/scripts/validate-after-reboot.sh)

## D01.06 · Archiver, compresser et restaurer avec tar, gzip et bzip2

**P03 · implemented · RHEL 10 NOT_TESTED.** P03 vérifie catalogue et restauration des archives. Le challenge change la sélection et les noms ambigus.

[Théorie](../projects/P03-backup-transfers/01-theory.md) · [Référence](../projects/P03-backup-transfers/02-command-reference.md) · [Guidé](../projects/P03-backup-transfers/03-guided-lab.md) · [Autonome](../projects/P03-backup-transfers/04-independent-lab.md) · [Challenge](../projects/P03-backup-transfers/08-challenge.md) · [Incidents](../projects/P03-backup-transfers/05-troubleshooting.md) · [Corrigé](../projects/P03-backup-transfers/solutions/solution.md) · [Assertions](../projects/P03-backup-transfers/scripts/validate.sh) · [Observations](../projects/P03-backup-transfers/tests/README.md)

Jeux relus P03-G01, P03-E01, P03-C01, incidents P03-I01. Assertions P03-A01, P03-A02, P03-A03, P03-A04.
Tests positifs T-P03-ARCHIVE. Tests négatifs T-P03-ARCHIVE. Observations selon le scénario.
Examen EX01 EX05 EX08 · EX01-C06, EX05-C03, EX08-C03.

Nominal · Lister la compression et comparer tous les octets restaurés.
Contre-test · Injecter un membre supplémentaire ou modifier la compression.
Persistance · Relire l’archive hors du répertoire source. [Point d’entrée](../projects/P03-backup-transfers/scripts/validate-after-reboot.sh)

## D01.07 · Créer et éditer des fichiers texte

**P01 · implemented · RHEL 10 NOT_TESTED.** P01 donne une modification de texte avec octets attendus. Le validateur ne peut connaître l’éditeur choisi.

[Théorie](../projects/P01-linux-command-line/01-theory.md) · [Référence](../projects/P01-linux-command-line/02-command-reference.md) · [Guidé](../projects/P01-linux-command-line/03-guided-lab.md) · [Autonome](../projects/P01-linux-command-line/04-independent-lab.md) · [Challenge](../projects/P01-linux-command-line/08-challenge.md) · [Incidents](../projects/P01-linux-command-line/05-troubleshooting.md) · [Corrigé](../projects/P01-linux-command-line/solutions/solution.md) · [Assertions](../projects/P01-linux-command-line/scripts/validate.sh) · [Observations](../projects/P01-linux-command-line/tests/README.md)

Jeux relus P01-G01, P01-E01, P01-C01, incidents P01-I01. Assertions P01-A06.
Tests positifs T-P01-FILES. Tests négatifs T-P01-FILES. Observations P01-M01.
Examen EX01 EX06 EX08 · EX01-C07, EX06-C04, EX08-C04.

Nominal · Éditer une copie au clavier et comparer la ligne attendue.
Contre-test · Modifier un séparateur ou oublier le saut de ligne.
Persistance · Relire depuis une session neuve. [Point d’entrée](../projects/P01-linux-command-line/scripts/validate-after-reboot.sh)

## D01.08 · Créer, supprimer, copier et déplacer fichiers et répertoires

**P01 · implemented · RHEL 10 NOT_TESTED.** P01 utilise des fichiers qui exigent quotage et arrêt des options. L’état final ne prouve pas l’historique des commandes.

[Théorie](../projects/P01-linux-command-line/01-theory.md) · [Référence](../projects/P01-linux-command-line/02-command-reference.md) · [Guidé](../projects/P01-linux-command-line/03-guided-lab.md) · [Autonome](../projects/P01-linux-command-line/04-independent-lab.md) · [Challenge](../projects/P01-linux-command-line/08-challenge.md) · [Incidents](../projects/P01-linux-command-line/05-troubleshooting.md) · [Corrigé](../projects/P01-linux-command-line/solutions/solution.md) · [Assertions](../projects/P01-linux-command-line/scripts/validate.sh) · [Observations](../projects/P01-linux-command-line/tests/README.md)

Jeux relus P01-G01, P01-E01, P01-C01, incidents P01-I01. Assertions P01-A01, P01-A02, P01-A03, P01-A04, P01-A05.
Tests positifs T-P01-FILES. Tests négatifs T-P01-FILES. Observations selon le scénario.
Examen EX01 EX05 EX07 · EX01-C08, EX05-C04, EX07-C04.

Nominal · Copier, déplacer et retirer uniquement les objets de la fixture.
Contre-test · Garder un témoin voisin et vérifier qu’une destination supplémentaire est détectée.
Persistance · Relire l’arborescence. [Point d’entrée](../projects/P01-linux-command-line/scripts/validate-after-reboot.sh)

## D01.09 · Créer des liens physiques et symboliques

**P01 · implemented · RHEL 10 NOT_TESTED.** P01 mesure inode et chaîne du lien. P09 complète avec des chemins qui contiennent des espaces.

[Théorie](../projects/P01-linux-command-line/01-theory.md) · [Référence](../projects/P01-linux-command-line/02-command-reference.md) · [Guidé](../projects/P01-linux-command-line/03-guided-lab.md) · [Autonome](../projects/P01-linux-command-line/04-independent-lab.md) · [Challenge](../projects/P01-linux-command-line/08-challenge.md) · [Incidents](../projects/P01-linux-command-line/05-troubleshooting.md) · [Corrigé](../projects/P01-linux-command-line/solutions/solution.md) · [Assertions](../projects/P01-linux-command-line/scripts/validate.sh) · [Observations](../projects/P01-linux-command-line/tests/README.md)

Jeux relus P01-G01, P01-E01, P01-C01, incidents P01-I02. Assertions P01-A07.
Tests positifs T-P01-FILES. Tests négatifs T-P01-FILES. Observations selon le scénario.
Examen EX01 EX06 EX08 · EX01-C09, EX06-C05, EX08-C05.

Nominal · Comparer périphérique et inode et suivre le lien symbolique.
Contre-test · Remplacer un lien dur par une copie identique.
Persistance · Vérifier les deux liens et le témoin après reboot. [Point d’entrée](../projects/P01-linux-command-line/scripts/validate-after-reboot.sh)

## D01.10 · Lire et modifier les permissions standard ugo/rwx

**P05 · partial · RHEL 10 NOT_TESTED.** P05 vérifie le mode et les accès sous les identités cibles. Le test de lot 8 refuse qu’un dossier remplace un fichier.

[Théorie](../projects/P05-permissions/01-theory.md) · [Référence](../projects/P05-permissions/02-command-reference.md) · [Guidé](../projects/P05-permissions/03-guided-lab.md) · [Autonome](../projects/P05-permissions/04-independent-lab.md) · [Challenge](../projects/P05-permissions/08-challenge.md) · [Incidents](../projects/P05-permissions/05-troubleshooting.md) · [Corrigé](../projects/P05-permissions/solutions/solution.md) · [Assertions](../projects/P05-permissions/scripts/validate.sh) · [Observations](../projects/P05-permissions/tests/README.md)

Jeux relus P05-G01, P05-E01, P05-C01, incidents P05-I01, P05-I02. Assertions P05-A01, P05-A02, P05-A03, P05-A04, P05-A05, P05-A06, P05-A07.
Tests positifs T-P05-MODE, T-P05-CLEANUP. Tests négatifs T-P05-MODE, T-P05-CLEANUP. Observations P05-M01.
Examen EX01 EX05 EX07 · EX01-C10, EX05-C05, EX07-C05.

Nominal · Créer un fichier 0640 et vérifier lecteur et propriétaire.
Contre-test · Tester avec 0666 et un compte étranger.
Persistance · Rouvrir une session et répéter lecture et refus. [Point d’entrée](../projects/P05-permissions/scripts/validate-after-reboot.sh)

## D01.11 · Trouver et utiliser man, info et /usr/share/doc

**P01 · implemented · RHEL 10 NOT_TESTED.** P01 demande une recherche effective dans man, info et /usr/share/doc. La présence d’un paquet ne prouve pas l’usage de la documentation.

[Théorie](../projects/P01-linux-command-line/01-theory.md) · [Référence](../projects/P01-linux-command-line/02-command-reference.md) · [Guidé](../projects/P01-linux-command-line/03-guided-lab.md) · [Autonome](../projects/P01-linux-command-line/04-independent-lab.md) · [Challenge](../projects/P01-linux-command-line/08-challenge.md) · [Incidents](../projects/P01-linux-command-line/05-troubleshooting.md) · [Corrigé](../projects/P01-linux-command-line/solutions/solution.md) · [Assertions](../projects/P01-linux-command-line/scripts/validate.sh) · [Observations](../projects/P01-linux-command-line/tests/README.md)

Jeux relus P01-G01, P01-E01, P01-C01, incidents P01-I01. Assertions P01-A09.
Tests positifs T-P01-DOC. Tests négatifs T-P01-DOC. Observations P01-M02.
Examen EX01 EX06 EX08 · EX01-C11, EX06-C06, EX08-C06.

Nominal · Présenter la page et appliquer une option issue du manuel.
Contre-test · Citer une option inexistante et la rechercher localement.
Persistance · Sans objet.

## D02.01 · Configurer l’accès à des dépôts RPM

**P07 · partial · RHEL 10 NOT_TESTED.** P07 sépare repo candidat, clé et métadonnée signée. Le moteur refuse les options de contournement du dépôt.

[Théorie](../projects/P07-rpm-repository/01-theory.md) · [Référence](../projects/P07-rpm-repository/02-command-reference.md) · [Guidé](../projects/P07-rpm-repository/03-guided-lab.md) · [Autonome](../projects/P07-rpm-repository/04-independent-lab.md) · [Challenge](../projects/P07-rpm-repository/08-challenge.md) · [Incidents](../projects/P07-rpm-repository/05-troubleshooting.md) · [Corrigé](../projects/P07-rpm-repository/solutions/solution.md) · [Assertions](../projects/P07-rpm-repository/scripts/validate.sh) · [Observations](../projects/P07-rpm-repository/tests/README.md)

Jeux relus P07-G01, P07-E01, P07-C01, incidents P07-I01. Assertions P07-A01, P07-A02, P07-A03.
Tests positifs T-P07-CONFIG, T-P07-CANDIDATE. Tests négatifs T-P07-CONFIG, T-P07-CANDIDATE. Observations P07-M01, P07-M02.
Examen EX02 EX05 EX07 · EX02-C01, EX05-C06, EX07-C06.

Nominal · Contrôler l’empreinte publique et la signature des métadonnées avec cache neuf.
Contre-test · Remplacer l’origine, la clé ou désactiver repo_gpgcheck.
Persistance · Vérifier que la configuration reste effective après redémarrage. [Point d’entrée](../projects/P07-rpm-repository/scripts/validate-after-reboot.sh)

## D02.02 · Installer et retirer des paquets RPM

**P06 · partial · RHEL 10 NOT_TESTED.** P06 sépare NEVRA, dépendance, signature, historique et intégrité des fichiers. Le retrait a besoin d’un relevé intermédiaire pour être attribué à la séance.

[Théorie](../projects/P06-rpm-package-administration/01-theory.md) · [Référence](../projects/P06-rpm-package-administration/02-command-reference.md) · [Guidé](../projects/P06-rpm-package-administration/03-guided-lab.md) · [Autonome](../projects/P06-rpm-package-administration/04-independent-lab.md) · [Challenge](../projects/P06-rpm-package-administration/08-challenge.md) · [Incidents](../projects/P06-rpm-package-administration/05-troubleshooting.md) · [Corrigé](../projects/P06-rpm-package-administration/solutions/solution.md) · [Assertions](../projects/P06-rpm-package-administration/scripts/validate.sh) · [Observations](../projects/P06-rpm-package-administration/tests/README.md)

Jeux relus P06-G01, P06-E01, P06-C01, incidents P06-I01, P06-I02. Assertions P06-A01, P06-A02, P06-A03, P06-A04, P06-A05, P06-A06, P06-A07.
Tests positifs T-P06-RPM. Tests négatifs T-P06-RPM. Observations P06-M01, P06-M02.
Examen EX02 EX06 EX08 · EX02-C02, EX06-C07, EX08-C07.

Nominal · Installer le couple signé, puis retirer le seul paquet obsolète.
Contre-test · Présenter un agent sans common, une mauvaise signature ou un fichier modifié.
Persistance · Relever inventaire et rpm -V au reboot. [Point d’entrée](../projects/P06-rpm-package-administration/scripts/validate-after-reboot.sh)

## D02.03 · Configurer l’accès à des dépôts Flatpak

**P08 · partial · RHEL 10 NOT_TESTED.** P08 distingue remotes utilisateur et système, génération et empreinte OSTree. Une URL disponible ne suffit pas.

[Théorie](../projects/P08-flatpak/01-theory.md) · [Référence](../projects/P08-flatpak/02-command-reference.md) · [Guidé](../projects/P08-flatpak/03-guided-lab.md) · [Autonome](../projects/P08-flatpak/04-independent-lab.md) · [Challenge](../projects/P08-flatpak/08-challenge.md) · [Incidents](../projects/P08-flatpak/05-troubleshooting.md) · [Corrigé](../projects/P08-flatpak/solutions/solution.md) · [Assertions](../projects/P08-flatpak/scripts/validate.sh) · [Observations](../projects/P08-flatpak/tests/README.md)

Jeux relus P08-G01, P08-E01, P08-C01, incidents P08-I01. Assertions P08-A01, P08-A02, P08-A03.
Tests positifs T-P08-REMOTE. Tests négatifs T-P08-REMOTE. Observations P08-M01, P08-M02.
Examen EX02 EX05 EX07 · EX02-C03, EX05-C07, EX07-C07.

Nominal · Lister le remote dans la portée demandée et comparer l’empreinte.
Contre-test · Activer no-gpg-verify ou inscrire la clé dans l’autre installation.
Persistance · Relire portée, origine et clé au reboot. [Point d’entrée](../projects/P08-flatpak/scripts/validate-after-reboot.sh)

## D02.04 · Installer et désinstaller des applications Flatpak

**P08 · partial · RHEL 10 NOT_TESTED.** P08 demande le runtime, l’application, son retrait témoin et un lancement. Cas négatif avec runtime absent.

[Théorie](../projects/P08-flatpak/01-theory.md) · [Référence](../projects/P08-flatpak/02-command-reference.md) · [Guidé](../projects/P08-flatpak/03-guided-lab.md) · [Autonome](../projects/P08-flatpak/04-independent-lab.md) · [Challenge](../projects/P08-flatpak/08-challenge.md) · [Incidents](../projects/P08-flatpak/05-troubleshooting.md) · [Corrigé](../projects/P08-flatpak/solutions/solution.md) · [Assertions](../projects/P08-flatpak/scripts/validate.sh) · [Observations](../projects/P08-flatpak/tests/README.md)

Jeux relus P08-G01, P08-E01, P08-C01, incidents P08-I01, P08-I02. Assertions P08-A04, P08-A05, P08-A06, P08-A07.
Tests positifs T-P08-RUNTIME, T-P08-REMOTE. Tests négatifs T-P08-RUNTIME, T-P08-REMOTE. Observations P08-M01, P08-M02.
Examen EX02 EX06 EX08 · EX02-C04, EX06-C08, EX08-C08.

Nominal · Lancer l’application en compte ordinaire et comparer sa réponse.
Contre-test · Installer dans la mauvaise portée ou omettre le runtime.
Persistance · Relancer après reboot depuis la même portée. [Point d’entrée](../projects/P08-flatpak/scripts/validate-after-reboot.sh)

## D03.01 · Exécuter du code selon une condition

**P09 · implemented · RHEL 10 NOT_TESTED.** P09 apprend le statut et les conditions. Les examens ajoutent bornes, zéros initiaux, valeurs invalides et arité stricte.

[Théorie](../projects/P09-bash-scripting/01-theory.md) · [Référence](../projects/P09-bash-scripting/02-command-reference.md) · [Guidé](../projects/P09-bash-scripting/03-guided-lab.md) · [Autonome](../projects/P09-bash-scripting/04-independent-lab.md) · [Challenge](../projects/P09-bash-scripting/08-challenge.md) · [Incidents](../projects/P09-bash-scripting/05-troubleshooting.md) · [Corrigé](../projects/P09-bash-scripting/solutions/solution.md) · [Assertions](../projects/P09-bash-scripting/scripts/validate.sh) · [Observations](../projects/P09-bash-scripting/tests/README.md)

Jeux relus P09-G01, P09-E01, P09-C01, incidents P09-I02. Assertions P09-A01, P09-A05, P09-A06, P09-A07, P09-A09.
Tests positifs T-P09-PROGRAM. Tests négatifs T-P09-PROGRAM. Observations P09-M01.
Examen EX02 EX05 EX07 · EX02-C05, EX05-C08, EX07-C08.

Nominal · Tester au seuil, juste en dessous et avec zéro.
Contre-test · Fournir négatif, vide, extra ou texte.
Persistance · Sans objet.

## D03.02 · Traiter une entrée de fichier ou de ligne de commande par boucle

**P09 · implemented · RHEL 10 NOT_TESTED.** P09 et le correcteur lisent un fichier dont la dernière ligne peut manquer de LF. Les scripts ne sont pas exécutés sous root.

[Théorie](../projects/P09-bash-scripting/01-theory.md) · [Référence](../projects/P09-bash-scripting/02-command-reference.md) · [Guidé](../projects/P09-bash-scripting/03-guided-lab.md) · [Autonome](../projects/P09-bash-scripting/04-independent-lab.md) · [Challenge](../projects/P09-bash-scripting/08-challenge.md) · [Incidents](../projects/P09-bash-scripting/05-troubleshooting.md) · [Corrigé](../projects/P09-bash-scripting/solutions/solution.md) · [Assertions](../projects/P09-bash-scripting/scripts/validate.sh) · [Observations](../projects/P09-bash-scripting/tests/README.md)

Jeux relus P09-G01, P09-E01, P09-C01, incidents P09-I01, P09-I02. Assertions P09-A01, P09-A02, P09-A03, P09-A07, P09-A08, P09-A09, P09-A10.
Tests positifs T-P09-PROGRAM. Tests négatifs T-P09-PROGRAM. Observations P09-M01.
Examen EX02 EX06 EX08 · EX02-C06, EX06-C09, EX08-C09.

Nominal · Sommer trois jeux à graines distinctes.
Contre-test · Donner ligne vide, signe, texte, zone inaccessible ou mauvais nombre d’arguments.
Persistance · Sans objet.

## D03.03 · Traiter les paramètres d’un script

**P09 · implemented · RHEL 10 NOT_TESTED.** P09 illustre les expansions et le passage des positions. Les tests exécutent un script réel avec des arguments vides et tabulations.

[Théorie](../projects/P09-bash-scripting/01-theory.md) · [Référence](../projects/P09-bash-scripting/02-command-reference.md) · [Guidé](../projects/P09-bash-scripting/03-guided-lab.md) · [Autonome](../projects/P09-bash-scripting/04-independent-lab.md) · [Challenge](../projects/P09-bash-scripting/08-challenge.md) · [Incidents](../projects/P09-bash-scripting/05-troubleshooting.md) · [Corrigé](../projects/P09-bash-scripting/solutions/solution.md) · [Assertions](../projects/P09-bash-scripting/scripts/validate.sh) · [Observations](../projects/P09-bash-scripting/tests/README.md)

Jeux relus P09-G01, P09-E01, P09-C01, incidents P09-I01. Assertions P09-A02, P09-A04, P09-A05, P09-A10.
Tests positifs T-P09-PROGRAM. Tests négatifs T-P09-PROGRAM. Observations P09-M01.
Examen EX02 EX05 EX08 · EX02-C07, EX05-C09, EX08-C10.

Nominal · Numéroter chaque argument intact, y compris une valeur vide.
Contre-test · Itérer sur $* non cité ou ne donner aucun argument.
Persistance · Sans objet.

## D03.04 · Réutiliser la sortie de commandes dans un script

**P10 · implemented · RHEL 10 NOT_TESTED.** P10 produit un rapport avec la vraie sortie d’une commande système. La dépendance au producteur doit être montrée en examen si exigée par le sujet.

[Théorie](../projects/P10-admin-toolkit/01-theory.md) · [Référence](../projects/P10-admin-toolkit/02-command-reference.md) · [Guidé](../projects/P10-admin-toolkit/03-guided-lab.md) · [Autonome](../projects/P10-admin-toolkit/04-independent-lab.md) · [Challenge](../projects/P10-admin-toolkit/08-challenge.md) · [Incidents](../projects/P10-admin-toolkit/05-troubleshooting.md) · [Corrigé](../projects/P10-admin-toolkit/solutions/solution.md) · [Assertions](../projects/P10-admin-toolkit/scripts/validate.sh) · [Observations](../projects/P10-admin-toolkit/tests/README.md)

Jeux relus P10-G01, P10-E01, P10-C01, incidents P10-I01, P10-I02. Assertions P10-A01, P10-A02, P10-A03, P10-A04, P10-A05.
Tests positifs T-P10-AUDIT. Tests négatifs T-P10-AUDIT. Observations P10-M01.
Examen EX02 EX06 EX07 · EX02-C08, EX06-C10, EX07-C09.

Nominal · Comparer le nombre de LF de plusieurs fichiers à celui de la commande.
Contre-test · Lire un dossier, fichier absent ou entrées supplémentaires.
Persistance · Sans objet.

## D04.01 · Démarrer, redémarrer et arrêter normalement

**P14 · partial · RHEL 10 NOT_TESTED.** P14 demande un arrêt ACPI et une observation côté VirtualBox. Un nouveau boot seul ne distingue pas reboot et arrêt complet.

[Théorie](../projects/P14-boot-recovery/01-theory.md) · [Référence](../projects/P14-boot-recovery/02-command-reference.md) · [Guidé](../projects/P14-boot-recovery/03-guided-lab.md) · [Autonome](../projects/P14-boot-recovery/04-independent-lab.md) · [Challenge](../projects/P14-boot-recovery/08-challenge.md) · [Incidents](../projects/P14-boot-recovery/05-troubleshooting.md) · [Corrigé](../projects/P14-boot-recovery/solutions/solution.md) · [Assertions](../projects/P14-boot-recovery/scripts/validate.sh) · [Observations](../projects/P14-boot-recovery/tests/README.md)

Jeux relus P14-G01, P14-E01, P14-C01, incidents P14-I01, P14-I02. Assertions P14-A01, P14-A03.
Tests positifs T-P14-CMDLINE. Tests négatifs T-P14-CMDLINE. Observations P14-M01, P14-M02.
Examen EX05 EX07 · EX05-C10, EX07-C10.

Nominal · Réunir l’événement d’arrêt, l’état éteint et le boot suivant.
Contre-test · Refuser un simple redémarrage quand l’arrêt complet est demandé.
Persistance · Corréler les deux boots au même UUID DMI. [Point d’entrée](../projects/P14-boot-recovery/scripts/validate-after-reboot.sh)

## D04.02 · Démarrer manuellement dans des cibles différentes

**P14 · partial · RHEL 10 NOT_TESTED.** P14 distingue cible ponctuelle de GRUB et valeur par défaut. Les gestes de console sont manuels.

[Théorie](../projects/P14-boot-recovery/01-theory.md) · [Référence](../projects/P14-boot-recovery/02-command-reference.md) · [Guidé](../projects/P14-boot-recovery/03-guided-lab.md) · [Autonome](../projects/P14-boot-recovery/04-independent-lab.md) · [Challenge](../projects/P14-boot-recovery/08-challenge.md) · [Incidents](../projects/P14-boot-recovery/05-troubleshooting.md) · [Corrigé](../projects/P14-boot-recovery/solutions/solution.md) · [Assertions](../projects/P14-boot-recovery/scripts/validate.sh) · [Observations](../projects/P14-boot-recovery/tests/README.md)

Jeux relus P14-G02, P14-E02, P14-C01, incidents P14-I01, P14-I02. Assertions P14-A02, P14-A03.
Tests positifs T-P14-CMDLINE. Tests négatifs T-P14-CMDLINE. Observations P14-M01, P14-M02.
Examen EX06 EX08 · EX06-C11, EX08-C11.

Nominal · Démarrer une fois en rescue et confirmer le défaut inchangé.
Contre-test · Modifier durablement default.target ou utiliser le mauvais boot.
Persistance · Revenir à la cible ordinaire et constater le défaut. [Point d’entrée](../projects/P14-boot-recovery/scripts/validate-after-reboot.sh)

## D04.03 · Interrompre le démarrage pour regagner l’accès au système

**P14 · partial · RHEL 10 NOT_TESTED.** P14 fournit une recette console et conservation de SELinux sur clone. Compétence à attester manuellement.

[Théorie](../projects/P14-boot-recovery/01-theory.md) · [Référence](../projects/P14-boot-recovery/02-command-reference.md) · [Guidé](../projects/P14-boot-recovery/03-guided-lab.md) · [Autonome](../projects/P14-boot-recovery/04-independent-lab.md) · [Challenge](../projects/P14-boot-recovery/08-challenge.md) · [Incidents](../projects/P14-boot-recovery/05-troubleshooting.md) · [Corrigé](../projects/P14-boot-recovery/solutions/solution.md) · [Assertions](../projects/P14-boot-recovery/scripts/validate.sh) · [Observations](../projects/P14-boot-recovery/tests/README.md)

Jeux relus P14-G03, P14-E03, P14-C01, incidents P14-I01, P14-I02. Assertions P14-A03, P14-A06.
Tests positifs T-P14-CMDLINE. Tests négatifs T-P14-CMDLINE. Observations P14-M01, P14-M02.
Examen EX07 · EX07-C11.

Nominal · Retrouver l’accès au compte fictif et à la cible normale.
Contre-test · Constater le refus si mauvais clone ou contexte non restauré.
Persistance · Rejouer l’accès après le boot normal sur le clone puis restaurer. [Point d’entrée](../projects/P14-boot-recovery/scripts/validate-after-reboot.sh)

## D04.04 · Repérer les processus consommateurs et les arrêter

**P11 · partial · RHEL 10 NOT_TESTED.** P11 lie le PID au tick et à l’UID avant signal et protège le témoin. Une trace de processus seul ne prouve pas sa charge.

[Théorie](../projects/P11-process-performance/01-theory.md) · [Référence](../projects/P11-process-performance/02-command-reference.md) · [Guidé](../projects/P11-process-performance/03-guided-lab.md) · [Autonome](../projects/P11-process-performance/04-independent-lab.md) · [Challenge](../projects/P11-process-performance/08-challenge.md) · [Incidents](../projects/P11-process-performance/05-troubleshooting.md) · [Corrigé](../projects/P11-process-performance/solutions/solution.md) · [Assertions](../projects/P11-process-performance/scripts/validate.sh) · [Observations](../projects/P11-process-performance/tests/README.md)

Jeux relus P11-G01, P11-E01, P11-C01, incidents P11-I01, P11-I02. Assertions P11-A01.
Tests positifs T-P11-IDENTITY. Tests négatifs T-P11-IDENTITY. Observations P11-M01, P11-M02.
Examen EX05 EX08 · EX05-C11, EX08-C12.

Nominal · Mesurer, identifier puis arrêter la charge prévue.
Contre-test · Utiliser un PID recyclé ou montrer que le témoin reste actif.
Persistance · Sans objet pour le processus transitoire.

## D04.05 · Ajuster l’ordonnancement des processus

**P11 · partial · RHEL 10 NOT_TESTED.** P11 compare NI présent, identité et état d’exécution. Le changement de priorité doit précéder l’arrêt.

[Théorie](../projects/P11-process-performance/01-theory.md) · [Référence](../projects/P11-process-performance/02-command-reference.md) · [Guidé](../projects/P11-process-performance/03-guided-lab.md) · [Autonome](../projects/P11-process-performance/04-independent-lab.md) · [Challenge](../projects/P11-process-performance/08-challenge.md) · [Incidents](../projects/P11-process-performance/05-troubleshooting.md) · [Corrigé](../projects/P11-process-performance/solutions/solution.md) · [Assertions](../projects/P11-process-performance/scripts/validate.sh) · [Observations](../projects/P11-process-performance/tests/README.md)

Jeux relus P11-G01, P11-E01, P11-C01, incidents P11-I01, P11-I02. Assertions P11-A01.
Tests positifs T-P11-IDENTITY. Tests négatifs T-P11-IDENTITY. Observations P11-M01, P11-M02.
Examen EX06 EX07 · EX06-C12, EX07-C12.

Nominal · Observer une modification sur le même worker vivant.
Contre-test · Relever un autre PID ou une valeur appliquée au mauvais groupe de tâches.
Persistance · Sans objet pour le processus transitoire.

## D04.06 · Gérer les profils de réglage des performances

**P11 · partial · RHEL 10 NOT_TESTED.** P11 relie tuned.service, profil actif et vérification. La recommandation seule ne suffit pas.

[Théorie](../projects/P11-process-performance/01-theory.md) · [Référence](../projects/P11-process-performance/02-command-reference.md) · [Guidé](../projects/P11-process-performance/03-guided-lab.md) · [Autonome](../projects/P11-process-performance/04-independent-lab.md) · [Challenge](../projects/P11-process-performance/08-challenge.md) · [Incidents](../projects/P11-process-performance/05-troubleshooting.md) · [Corrigé](../projects/P11-process-performance/solutions/solution.md) · [Assertions](../projects/P11-process-performance/scripts/validate.sh) · [Observations](../projects/P11-process-performance/tests/README.md)

Jeux relus P11-G01, P11-E01, P11-C01, incidents P11-I01, P11-I02. Assertions P11-A02, P11-A03, P11-A04, P11-A05.
Tests positifs T-P11-IDENTITY. Tests négatifs T-P11-IDENTITY. Observations P11-M01, P11-M02.
Examen EX05 EX08 · EX05-C12, EX08-C13.

Nominal · Activer virtual-guest et comparer active, verify et journal.
Contre-test · Garder un profil différent ou désactiver le service.
Persistance · Rejouer active et verify au boot suivant. [Point d’entrée](../projects/P11-process-performance/scripts/validate-after-reboot.sh)

## D04.07 · Localiser et interpréter journaux et fichiers de log

**P13 · partial · RHEL 10 NOT_TESTED.** P13 donne un marqueur lié à une unité, un boot, une priorité et une fenêtre. L’examen vérifie la restitution de lecture par évaluation manuelle.

[Théorie](../projects/P13-system-logging/01-theory.md) · [Référence](../projects/P13-system-logging/02-command-reference.md) · [Guidé](../projects/P13-system-logging/03-guided-lab.md) · [Autonome](../projects/P13-system-logging/04-independent-lab.md) · [Challenge](../projects/P13-system-logging/08-challenge.md) · [Incidents](../projects/P13-system-logging/05-troubleshooting.md) · [Corrigé](../projects/P13-system-logging/solutions/solution.md) · [Assertions](../projects/P13-system-logging/scripts/validate.sh) · [Observations](../projects/P13-system-logging/tests/README.md)

Jeux relus P13-G01, P13-E01, P13-C01, incidents P13-I01, P13-I02. Assertions P13-A01, P13-A02.
Tests positifs T-P13-JOURNAL. Tests négatifs T-P13-JOURNAL. Observations P13-M01, P13-M02.
Examen EX02 EX06 EX07 · EX02-C09, EX06-C13, EX07-C13.

Nominal · Trouver l’événement puis expliquer temps et priorité.
Contre-test · Interroger le mauvais boot ou un identifiant approchant.
Persistance · Si requis, relire la référence exacte du boot passé. [Point d’entrée](../projects/P13-system-logging/scripts/validate-after-reboot.sh)

## D04.08 · Conserver les journaux système

**P13 · partial · RHEL 10 NOT_TESTED.** P13 crée puis retrouve exactement le marqueur antérieur. Relire le fichier de configuration ne prouve pas le résultat.

[Théorie](../projects/P13-system-logging/01-theory.md) · [Référence](../projects/P13-system-logging/02-command-reference.md) · [Guidé](../projects/P13-system-logging/03-guided-lab.md) · [Autonome](../projects/P13-system-logging/04-independent-lab.md) · [Challenge](../projects/P13-system-logging/08-challenge.md) · [Incidents](../projects/P13-system-logging/05-troubleshooting.md) · [Corrigé](../projects/P13-system-logging/solutions/solution.md) · [Assertions](../projects/P13-system-logging/scripts/validate.sh) · [Observations](../projects/P13-system-logging/tests/README.md)

Jeux relus P13-G01, P13-E01, P13-C01, incidents P13-I01, P13-I02. Assertions P13-A02, P13-A03.
Tests positifs T-P13-JOURNAL. Tests négatifs T-P13-JOURNAL. Observations P13-M01, P13-M02.
Examen EX02 EX05 EX08 · EX02-C10, EX05-C13, EX08-C14.

Nominal · Émettre et retrouver le même événement au boot précédant le reboot.
Contre-test · Configurer Storage=volatile sur un snapshot de test et constater la disparition.
Persistance · Lister deux boots, corréler _BOOT_ID et conserver le relevé. [Point d’entrée](../projects/P13-system-logging/scripts/validate-after-reboot.sh)

## D04.09 · Démarrer, arrêter et contrôler un service réseau

**P12 · partial · RHEL 10 NOT_TESTED.** P12 observe valeurs systemd, socket, requête et arrêt réel. En examen les gestes transitoires demandent un témoin.

[Théorie](../projects/P12-systemd-services/01-theory.md) · [Référence](../projects/P12-systemd-services/02-command-reference.md) · [Guidé](../projects/P12-systemd-services/03-guided-lab.md) · [Autonome](../projects/P12-systemd-services/04-independent-lab.md) · [Challenge](../projects/P12-systemd-services/08-challenge.md) · [Incidents](../projects/P12-systemd-services/05-troubleshooting.md) · [Corrigé](../projects/P12-systemd-services/solutions/solution.md) · [Assertions](../projects/P12-systemd-services/scripts/validate.sh) · [Observations](../projects/P12-systemd-services/tests/README.md)

Jeux relus P12-G01, P12-E01, P12-C01, incidents P12-I01, P12-I02. Assertions P12-A01, P12-A03, P12-A05, P12-A06, P12-A07, P12-A08, P12-A09.
Tests positifs T-P12-HTTP, T-P12-TCP. Tests négatifs T-P12-HTTP, T-P12-TCP. Observations P12-M01, P12-M02.
Examen EX02 EX06 EX07 · EX02-C11, EX06-C14, EX07-C14.

Nominal · Arrêter, observer l’absence, redémarrer et obtenir le corps attendu.
Contre-test · Laisser un service active sans socket ni réponse, ou sur le mauvais port.
Persistance · Selon le sujet, contrôler l’activation ou conserver la preuve transitoire. [Point d’entrée](../projects/P12-systemd-services/scripts/validate-after-reboot.sh)

## D04.10 · Transférer des fichiers de façon sécurisée entre hôtes

**P03 · partial · RHEL 10 NOT_TESTED.** P03 mesure empreinte hôte, rôle du pair et SHA-256. Une copie locale identique ne démontre pas le transfert.

[Théorie](../projects/P03-backup-transfers/01-theory.md) · [Référence](../projects/P03-backup-transfers/02-command-reference.md) · [Guidé](../projects/P03-backup-transfers/03-guided-lab.md) · [Autonome](../projects/P03-backup-transfers/04-independent-lab.md) · [Challenge](../projects/P03-backup-transfers/08-challenge.md) · [Incidents](../projects/P03-backup-transfers/05-troubleshooting.md) · [Corrigé](../projects/P03-backup-transfers/solutions/solution.md) · [Assertions](../projects/P03-backup-transfers/scripts/validate.sh) · [Observations](../projects/P03-backup-transfers/tests/README.md)

Jeux relus P03-G01, P03-E01, P03-C01, incidents P03-I02. Assertions P03-A06, P03-A07.
Tests positifs T-P03-ARCHIVE, T-P03-PEER. Tests négatifs T-P03-ARCHIVE, T-P03-PEER. Observations P03-M01.
Examen EX01 EX05 EX08 · EX01-C12, EX05-C14, EX08-C15.

Nominal · Transférer sur le vrai pair et comparer les octets.
Contre-test · Présenter un autre fichier ou une autre identité distante.
Persistance · Vérifier la réception depuis le pair après le transfert. [Point d’entrée](../projects/P03-backup-transfers/scripts/validate-after-reboot.sh)

## D05.01 · Lister, créer et supprimer des partitions GPT

**P17 · partial · RHEL 10 NOT_TESTED.** P17 lie numéro, type et alignement à la table GPT des VDI approuvés. Le cycle de suppression est observé séparément.

[Théorie](../projects/P17-disk-filesystems/01-theory.md) · [Référence](../projects/P17-disk-filesystems/02-command-reference.md) · [Guidé](../projects/P17-disk-filesystems/03-guided-lab.md) · [Autonome](../projects/P17-disk-filesystems/04-independent-lab.md) · [Challenge](../projects/P17-disk-filesystems/08-challenge.md) · [Incidents](../projects/P17-disk-filesystems/05-troubleshooting.md) · [Corrigé](../projects/P17-disk-filesystems/solutions/solution.md) · [Assertions](../projects/P17-disk-filesystems/scripts/validate.sh) · [Observations](../projects/P17-disk-filesystems/tests/README.md)

Jeux relus P17-G01, P17-E01, P17-C01, incidents P17-I01, P17-I02. Assertions P17-A01, P17-A02.
Tests positifs T-STORAGE-IDENTITY, T-STORAGE-MOUNTS, T-STORAGE-UNIQUENESS. Tests négatifs T-STORAGE-IDENTITY, T-STORAGE-MOUNTS, T-STORAGE-UNIQUENESS. Observations P17-M01, P17-M02.
Examen EX03 EX05 EX07 · EX03-C01, EX03-C02, EX05-C15, EX05-C16, EX07-C15, EX07-C16.

Nominal · Créer puis retirer la partition temporaire et relever les identités des partitions attendues.
Contre-test · Choisir un type ou numéro différent ou utiliser un disque hors inventaire.
Persistance · Comparer PARTUUID, type, départ et taille. [Point d’entrée](../projects/P17-disk-filesystems/scripts/validate-after-reboot.sh)

## D05.02 · Créer et retirer des volumes physiques LVM

**P18 · partial · RHEL 10 NOT_TESTED.** P18 et l’examen distinguent signatures des deux PV et geste sur le PV temporaire vide.

[Théorie](../projects/P18-lvm/01-theory.md) · [Référence](../projects/P18-lvm/02-command-reference.md) · [Guidé](../projects/P18-lvm/03-guided-lab.md) · [Autonome](../projects/P18-lvm/04-independent-lab.md) · [Challenge](../projects/P18-lvm/08-challenge.md) · [Incidents](../projects/P18-lvm/05-troubleshooting.md) · [Corrigé](../projects/P18-lvm/solutions/solution.md) · [Assertions](../projects/P18-lvm/scripts/validate.sh) · [Observations](../projects/P18-lvm/tests/README.md)

Jeux relus P18-G01, P18-E01, P18-C01, incidents P18-I01, P18-I02. Assertions P18-A01, P18-A02.
Tests positifs T-STORAGE-LVM, T-STORAGE-WITNESS, T-STORAGE-UNIQUENESS. Tests négatifs T-STORAGE-LVM, T-STORAGE-WITNESS, T-STORAGE-UNIQUENESS. Observations P18-M01, P18-M02.
Examen EX03 EX06 EX08 · EX03-C03, EX03-C04, EX06-C15, EX06-C16, EX08-C16, EX08-C17.

Nominal · Lire les UUID des deux PV, créer puis retirer le témoin hors groupe sur le VDI autorisé.
Contre-test · Tester PV étranger, UUID dupliqué ou signature restante.
Persistance · Vérifier identité et signatures sur les mêmes deux VDI. [Point d’entrée](../projects/P18-lvm/scripts/validate-after-reboot.sh)

## D05.03 · Affecter des volumes physiques à des groupes de volumes

**P18 · partial · RHEL 10 NOT_TESTED.** P18 compare métadonnées de groupe et membres. Le moteur distingue le VG conservé et l’ajout prévu de B2.

[Théorie](../projects/P18-lvm/01-theory.md) · [Référence](../projects/P18-lvm/02-command-reference.md) · [Guidé](../projects/P18-lvm/03-guided-lab.md) · [Autonome](../projects/P18-lvm/04-independent-lab.md) · [Challenge](../projects/P18-lvm/08-challenge.md) · [Incidents](../projects/P18-lvm/05-troubleshooting.md) · [Corrigé](../projects/P18-lvm/solutions/solution.md) · [Assertions](../projects/P18-lvm/scripts/validate.sh) · [Observations](../projects/P18-lvm/tests/README.md)

Jeux relus P18-G01, P18-E01, P18-C01, incidents P18-I01, P18-I02. Assertions P18-A01, P18-A02.
Tests positifs T-STORAGE-LVM, T-STORAGE-WITNESS, T-STORAGE-UNIQUENESS. Tests négatifs T-STORAGE-LVM, T-STORAGE-WITNESS, T-STORAGE-UNIQUENESS. Observations P18-M01, P18-M02.
Examen EX03 EX05 EX07 · EX03-C05, EX03-C06, EX05-C17, EX05-C18, EX07-C17, EX07-C18.

Nominal · Capturer le VG avant ajout et après B2.
Contre-test · Relever un PV hors rôle ou un nouveau VG du même nom.
Persistance · Comparer UUID VG et membership PV. [Point d’entrée](../projects/P18-lvm/scripts/validate-after-reboot.sh)

## D05.04 · Créer et supprimer des volumes logiques

**P18 · partial · RHEL 10 NOT_TESTED.** P18 mesure volume logique, segments et ascendance. Le geste de retrait demande sa propre observation.

[Théorie](../projects/P18-lvm/01-theory.md) · [Référence](../projects/P18-lvm/02-command-reference.md) · [Guidé](../projects/P18-lvm/03-guided-lab.md) · [Autonome](../projects/P18-lvm/04-independent-lab.md) · [Challenge](../projects/P18-lvm/08-challenge.md) · [Incidents](../projects/P18-lvm/05-troubleshooting.md) · [Corrigé](../projects/P18-lvm/solutions/solution.md) · [Assertions](../projects/P18-lvm/scripts/validate.sh) · [Observations](../projects/P18-lvm/tests/README.md)

Jeux relus P18-G01, P18-E01, P18-C01, incidents P18-I01, P18-I02. Assertions P18-A01, P18-A02, P18-A03.
Tests positifs T-STORAGE-LVM, T-STORAGE-WITNESS, T-STORAGE-UNIQUENESS. Tests négatifs T-STORAGE-LVM, T-STORAGE-WITNESS, T-STORAGE-UNIQUENESS. Observations P18-M01, P18-M02.
Examen EX03 EX06 EX08 · EX03-C07, EX03-C08, EX06-C17, EX06-C18, EX08-C18, EX08-C19.

Nominal · Vérifier la taille de work puis retirer uniquement un volume temporaire vide.
Contre-test · Présenter un LV de même nom sur autre VG ou une taille différente.
Persistance · Relire UUID, segments et disponibilité. [Point d’entrée](../projects/P18-lvm/scripts/validate-after-reboot.sh)

## D05.05 · Monter automatiquement par UUID ou label

**P19 · partial · RHEL 10 NOT_TESTED.** P19 distingue montage runtime et déclaration, y compris préservation des lignes fstab étrangères.

[Théorie](../projects/P19-mounts-swap/01-theory.md) · [Référence](../projects/P19-mounts-swap/02-command-reference.md) · [Guidé](../projects/P19-mounts-swap/03-guided-lab.md) · [Autonome](../projects/P19-mounts-swap/04-independent-lab.md) · [Challenge](../projects/P19-mounts-swap/08-challenge.md) · [Incidents](../projects/P19-mounts-swap/05-troubleshooting.md) · [Corrigé](../projects/P19-mounts-swap/solutions/solution.md) · [Assertions](../projects/P19-mounts-swap/scripts/validate.sh) · [Observations](../projects/P19-mounts-swap/tests/README.md)

Jeux relus P19-G01, P19-E01, P19-C01, incidents P19-I01, P19-I02. Assertions P19-A01, P19-A03, P19-A05.
Tests positifs T-STORAGE-MOUNTS, T-STORAGE-FSTAB, T-STORAGE-WITNESS, T-STORAGE-UNIQUENESS. Tests négatifs T-STORAGE-MOUNTS, T-STORAGE-FSTAB, T-STORAGE-WITNESS, T-STORAGE-UNIQUENESS. Observations P19-M01, P19-M02.
Examen EX03 EX05 EX07 · EX03-C09, EX05-C19, EX07-C19.

Nominal · Vérifier résolution UUID, options et montage effectif.
Contre-test · Utiliser UUID faux, noauto ou supprimer une autre ligne fstab.
Persistance · Attendre le vrai boot sans mount manuel. [Point d’entrée](../projects/P19-mounts-swap/scripts/validate-after-reboot.sh)

## D05.06 · Ajouter partitions, LV et swap en préservant les données

**P19 · partial · RHEL 10 NOT_TESTED.** P19 et l’examen demandent l’intégrité du témoin externe, présence de swap et persistance.

[Théorie](../projects/P19-mounts-swap/01-theory.md) · [Référence](../projects/P19-mounts-swap/02-command-reference.md) · [Guidé](../projects/P19-mounts-swap/03-guided-lab.md) · [Autonome](../projects/P19-mounts-swap/04-independent-lab.md) · [Challenge](../projects/P19-mounts-swap/08-challenge.md) · [Incidents](../projects/P19-mounts-swap/05-troubleshooting.md) · [Corrigé](../projects/P19-mounts-swap/solutions/solution.md) · [Assertions](../projects/P19-mounts-swap/scripts/validate.sh) · [Observations](../projects/P19-mounts-swap/tests/README.md)

Jeux relus P19-G01, P19-E01, P19-C01, incidents P19-I01, P19-I02. Assertions P19-A01, P19-A02, P19-A03, P19-A04, P19-A06.
Tests positifs T-STORAGE-MOUNTS, T-STORAGE-FSTAB, T-STORAGE-WITNESS, T-STORAGE-UNIQUENESS. Tests négatifs T-STORAGE-MOUNTS, T-STORAGE-FSTAB, T-STORAGE-WITNESS, T-STORAGE-UNIQUENESS. Observations P19-M01, P19-M02.
Examen EX03 EX06 EX08 · EX03-C10, EX06-C19, EX08-C20.

Nominal · Relire le SHA-256 d’A1, vérifier le support et swapon.
Contre-test · Recréer les données, retirer la déclaration ou monter une autre source.
Persistance · Relire swap effective et témoin corrélé au VDI. [Point d’entrée](../projects/P19-mounts-swap/scripts/validate-after-reboot.sh)

## D06.01 · Créer, utiliser, monter et démonter VFAT, ext4 et XFS

**P17 · partial · RHEL 10 NOT_TESTED.** P17 sépare type GPT et système de fichiers. Le cycle lecture, écriture et démontage a son propre critère dans les examens.

[Théorie](../projects/P17-disk-filesystems/01-theory.md) · [Référence](../projects/P17-disk-filesystems/02-command-reference.md) · [Guidé](../projects/P17-disk-filesystems/03-guided-lab.md) · [Autonome](../projects/P17-disk-filesystems/04-independent-lab.md) · [Challenge](../projects/P17-disk-filesystems/08-challenge.md) · [Incidents](../projects/P17-disk-filesystems/05-troubleshooting.md) · [Corrigé](../projects/P17-disk-filesystems/solutions/solution.md) · [Assertions](../projects/P17-disk-filesystems/scripts/validate.sh) · [Observations](../projects/P17-disk-filesystems/tests/README.md)

Jeux relus P17-G01, P17-E01, P17-C01, incidents P17-I01, P17-I02. Assertions P17-A01, P17-A03, P17-A04.
Tests positifs T-STORAGE-IDENTITY, T-STORAGE-MOUNTS, T-STORAGE-UNIQUENESS. Tests négatifs T-STORAGE-IDENTITY, T-STORAGE-MOUNTS, T-STORAGE-UNIQUENESS. Observations P17-M01, P17-M02.
Examen EX03 EX05 EX07 · EX03-C11, EX03-C12, EX05-C20, EX05-C21, EX07-C20, EX07-C21.

Nominal · Monter chacun des trois formats, écrire et démonter puis exécuter la recette requise.
Contre-test · Recréer un volume sur le mauvais format ou conserver un montage parasite.
Persistance · Confirmer les montages persistants avec même source. [Point d’entrée](../projects/P17-disk-filesystems/scripts/validate-after-reboot.sh)

## D06.02 · Monter et démonter des systèmes de fichiers NFS

**P20 · partial · RHEL 10 NOT_TESTED.** P20 impose la source et le résultat NFS du client. L’exporteur et le client ont des rôles distincts.

[Théorie](../projects/P20-nfs-autofs/01-theory.md) · [Référence](../projects/P20-nfs-autofs/02-command-reference.md) · [Guidé](../projects/P20-nfs-autofs/03-guided-lab.md) · [Autonome](../projects/P20-nfs-autofs/04-independent-lab.md) · [Challenge](../projects/P20-nfs-autofs/08-challenge.md) · [Incidents](../projects/P20-nfs-autofs/05-troubleshooting.md) · [Corrigé](../projects/P20-nfs-autofs/solutions/solution.md) · [Assertions](../projects/P20-nfs-autofs/scripts/validate.sh) · [Observations](../projects/P20-nfs-autofs/tests/README.md)

Jeux relus P20-G01, P20-E01, P20-C01, incidents P20-I01, P20-I02. Assertions P20-A01, P20-A02, P20-A03, P20-A04, P20-A10, P20-A11, P20-A12.
Tests positifs T-P20-NFS, T-STORAGE-GUARDS, T-NFS-SESSION. Tests négatifs T-P20-NFS, T-STORAGE-GUARDS, T-NFS-SESSION. Observations P20-M01, P20-M02.
Examen EX03 EX06 EX08 · EX03-C13, EX06-C20, EX08-C21.

Nominal · Lire le témoin depuis le rôle prévu et relever version et options du montage.
Contre-test · Fournir un export, une source ou une version divergente.
Persistance · Rejouer la lecture après reboot si montage permanent. [Point d’entrée](../projects/P20-nfs-autofs/scripts/validate-after-reboot.sh)

## D06.03 · Configurer autofs

**P20 · partial · RHEL 10 NOT_TESTED.** P20 et le moteur exam distinguent point au repos, déclenchement, témoin, expiration et nouvel accès.

[Théorie](../projects/P20-nfs-autofs/01-theory.md) · [Référence](../projects/P20-nfs-autofs/02-command-reference.md) · [Guidé](../projects/P20-nfs-autofs/03-guided-lab.md) · [Autonome](../projects/P20-nfs-autofs/04-independent-lab.md) · [Challenge](../projects/P20-nfs-autofs/08-challenge.md) · [Incidents](../projects/P20-nfs-autofs/05-troubleshooting.md) · [Corrigé](../projects/P20-nfs-autofs/solutions/solution.md) · [Assertions](../projects/P20-nfs-autofs/scripts/validate.sh) · [Observations](../projects/P20-nfs-autofs/tests/README.md)

Jeux relus P20-G01, P20-E01, P20-C01, incidents P20-I01, P20-I02. Assertions P20-A01, P20-A05, P20-A06, P20-A07, P20-A08, P20-A09.
Tests positifs T-P20-NFS, T-STORAGE-GUARDS, T-NFS-SESSION. Tests négatifs T-P20-NFS, T-STORAGE-GUARDS, T-NFS-SESSION. Observations P20-M01, P20-M02.
Examen EX03 EX05 EX08 · EX03-C14, EX05-C22, EX08-C22.

Nominal · Relever le cycle complet sans forcer le démontage.
Contre-test · Mapper une destination différente ou maintenir le montage occupé.
Persistance · Refaire le cycle sur nouveau boot avant intervention. [Point d’entrée](../projects/P20-nfs-autofs/scripts/validate-after-reboot.sh)

## D06.04 · Étendre des volumes logiques existants

**P18 · partial · RHEL 10 NOT_TESTED.** P18 sépare le LV de la capacité du FS. Le moteur exact compare superbloc ext4 et témoin externe.

[Théorie](../projects/P18-lvm/01-theory.md) · [Référence](../projects/P18-lvm/02-command-reference.md) · [Guidé](../projects/P18-lvm/03-guided-lab.md) · [Autonome](../projects/P18-lvm/04-independent-lab.md) · [Challenge](../projects/P18-lvm/08-challenge.md) · [Incidents](../projects/P18-lvm/05-troubleshooting.md) · [Corrigé](../projects/P18-lvm/solutions/solution.md) · [Assertions](../projects/P18-lvm/scripts/validate.sh) · [Observations](../projects/P18-lvm/tests/README.md)

Jeux relus P18-G01, P18-E01, P18-C01, incidents P18-I01, P18-I02. Assertions P18-A01, P18-A03, P18-A04, P18-A05.
Tests positifs T-STORAGE-LVM, T-STORAGE-WITNESS, T-STORAGE-UNIQUENESS. Tests négatifs T-STORAGE-LVM, T-STORAGE-WITNESS, T-STORAGE-UNIQUENESS. Observations P18-M01, P18-M02.
Examen EX03 EX06 EX07 · EX03-C15, EX06-C21, EX07-C22.

Nominal · Conserver UUID LV/FS et témoin puis augmenter les deux capacités.
Contre-test · Agrandir seulement le LV ou remplacer le FS par un nouveau.
Persistance · Confirmer capacité, UUID, source, options et données. [Point d’entrée](../projects/P18-lvm/scripts/validate-after-reboot.sh)

## D06.05 · Diagnostiquer et corriger les permissions de fichiers

**P05 · partial · RHEL 10 NOT_TESTED.** P05 lie SGID, mode et résultat sous groupes distincts. Un mode exact ne suffit pas si le parent bloque.

[Théorie](../projects/P05-permissions/01-theory.md) · [Référence](../projects/P05-permissions/02-command-reference.md) · [Guidé](../projects/P05-permissions/03-guided-lab.md) · [Autonome](../projects/P05-permissions/04-independent-lab.md) · [Challenge](../projects/P05-permissions/08-challenge.md) · [Incidents](../projects/P05-permissions/05-troubleshooting.md) · [Corrigé](../projects/P05-permissions/solutions/solution.md) · [Assertions](../projects/P05-permissions/scripts/validate.sh) · [Observations](../projects/P05-permissions/tests/README.md)

Jeux relus P05-G01, P05-E01, P05-C01, incidents P05-I01, P05-I02. Assertions P05-A04, P05-A05, P05-A06, P05-A07.
Tests positifs T-P05-MODE, T-P05-CLEANUP. Tests négatifs T-P05-MODE, T-P05-CLEANUP. Observations P05-M01.
Examen EX01 EX03 EX05 EX08 · EX01-C13, EX01-C14, EX03-C16, EX03-C17, EX05-C23, EX05-C24, EX08-C23, EX08-C24.

Nominal · Écrire en tant que membre et constater héritage et mode.
Contre-test · Refuser le compte hors groupe sans toucher aux autres répertoires.
Persistance · Ouvrir une nouvelle session avant de mesurer les mêmes accès. [Point d’entrée](../projects/P05-permissions/scripts/validate-after-reboot.sh)

## D07.01 · Planifier des tâches avec at, cron et les timers systemd

**P15 · partial · RHEL 10 NOT_TESTED.** P15 sépare at, cron et timer avec marqueurs ponctuels. Les tests de fenêtre hors VM ne prouvent pas les lanceurs RHEL.

[Théorie](../projects/P15-scheduled-maintenance/01-theory.md) · [Référence](../projects/P15-scheduled-maintenance/02-command-reference.md) · [Guidé](../projects/P15-scheduled-maintenance/03-guided-lab.md) · [Autonome](../projects/P15-scheduled-maintenance/04-independent-lab.md) · [Challenge](../projects/P15-scheduled-maintenance/08-challenge.md) · [Incidents](../projects/P15-scheduled-maintenance/05-troubleshooting.md) · [Corrigé](../projects/P15-scheduled-maintenance/solutions/solution.md) · [Assertions](../projects/P15-scheduled-maintenance/scripts/validate.sh) · [Observations](../projects/P15-scheduled-maintenance/tests/README.md)

Jeux relus P15-G01, P15-E01, P15-C01, incidents P15-I01, P15-I02. Assertions P15-A01, P15-A02, P15-A03, P15-A04, P15-A05, P15-A06, P15-A07, P15-A08.
Tests positifs T-P15-WINDOW. Tests négatifs T-P15-WINDOW. Observations P15-M01, P15-M02.
Examen EX02 EX05 EX07 · EX02-C12, EX02-C13, EX02-C14, EX05-C25, EX05-C26, EX05-C27, EX07-C23, EX07-C24, EX07-C25.

Nominal · Observer le job at consommé et deux événements distincts pour les périodiques.
Contre-test · Présenter une trace hors fenêtre, mauvais boot ou chronologie non corrélée.
Persistance · Rejouer cron et timer, garder at comme observation ponctuelle. [Point d’entrée](../projects/P15-scheduled-maintenance/scripts/validate-after-reboot.sh)

## D07.02 · Démarrer et arrêter des services et activer leur démarrage automatique

**P12 · partial · RHEL 10 NOT_TESTED.** P12 et EX08 mesurent effet et activation. Un fichier survivant seul ne montre pas que l’unité a tourné.

[Théorie](../projects/P12-systemd-services/01-theory.md) · [Référence](../projects/P12-systemd-services/02-command-reference.md) · [Guidé](../projects/P12-systemd-services/03-guided-lab.md) · [Autonome](../projects/P12-systemd-services/04-independent-lab.md) · [Challenge](../projects/P12-systemd-services/08-challenge.md) · [Incidents](../projects/P12-systemd-services/05-troubleshooting.md) · [Corrigé](../projects/P12-systemd-services/solutions/solution.md) · [Assertions](../projects/P12-systemd-services/scripts/validate.sh) · [Observations](../projects/P12-systemd-services/tests/README.md)

Jeux relus P12-G01, P12-E01, P12-C01, incidents P12-I01, P12-I02. Assertions P12-A02, P12-A03, P12-A04, P12-A06, P12-A07, P12-A08, P12-A09, P12-A10, P12-A11.
Tests positifs T-P12-HTTP, T-P12-TCP. Tests négatifs T-P12-HTTP, T-P12-TCP. Observations P12-M01, P12-M02.
Examen EX02 EX06 EX08 · EX02-C15, EX06-C22, EX08-C25.

Nominal · Activer, observer le lancement et la réponse ou le témoin du nouveau boot.
Contre-test · Créer un témoin antérieur et laisser l’unité inactive ou invalide.
Persistance · Confirmer la nouvelle invocation et l’effet avant relance. [Point d’entrée](../projects/P12-systemd-services/scripts/validate-after-reboot.sh)

## D07.03 · Configurer une cible de démarrage par défaut

**P14 · partial · RHEL 10 NOT_TESTED.** P14 oppose la cible actuelle au défaut enregistré. Vérifier les deux.

[Théorie](../projects/P14-boot-recovery/01-theory.md) · [Référence](../projects/P14-boot-recovery/02-command-reference.md) · [Guidé](../projects/P14-boot-recovery/03-guided-lab.md) · [Autonome](../projects/P14-boot-recovery/04-independent-lab.md) · [Challenge](../projects/P14-boot-recovery/08-challenge.md) · [Incidents](../projects/P14-boot-recovery/05-troubleshooting.md) · [Corrigé](../projects/P14-boot-recovery/solutions/solution.md) · [Assertions](../projects/P14-boot-recovery/scripts/validate.sh) · [Observations](../projects/P14-boot-recovery/tests/README.md)

Jeux relus P14-G04, P14-E04, P14-C01, incidents P14-I01, P14-I02. Assertions P14-A02, P14-A03.
Tests positifs T-P14-CMDLINE. Tests négatifs T-P14-CMDLINE. Observations P14-M01, P14-M02.
Examen EX05 EX07 · EX05-C28, EX07-C26.

Nominal · Démarrer en multi-utilisateur et constater le défaut attendu.
Contre-test · Isoler la cible seulement pour la session puis constater la différence au redémarrage.
Persistance · Comparer défaut et cible active. [Point d’entrée](../projects/P14-boot-recovery/scripts/validate-after-reboot.sh)

## D07.04 · Configurer un client de synchronisation horaire

**P16 · partial · RHEL 10 NOT_TESTED.** P16 emploie la source interne Chrony avec sélection, Reach et stratum. L’état actif ne prouve pas la convergence.

[Théorie](../projects/P16-time-synchronization/01-theory.md) · [Référence](../projects/P16-time-synchronization/02-command-reference.md) · [Guidé](../projects/P16-time-synchronization/03-guided-lab.md) · [Autonome](../projects/P16-time-synchronization/04-independent-lab.md) · [Challenge](../projects/P16-time-synchronization/08-challenge.md) · [Incidents](../projects/P16-time-synchronization/05-troubleshooting.md) · [Corrigé](../projects/P16-time-synchronization/solutions/solution.md) · [Assertions](../projects/P16-time-synchronization/scripts/validate.sh) · [Observations](../projects/P16-time-synchronization/tests/README.md)

Jeux relus P16-G01, P16-E01, P16-C01, incidents P16-I01, P16-I02. Assertions P16-A01, P16-A02, P16-A03, P16-A04.
Tests positifs T-P16-SOURCES. Tests négatifs T-P16-SOURCES. Observations P16-M01, P16-M02.
Examen EX06 EX08 · EX06-C23, EX08-C26.

Nominal · Observer la référence sélectionnée, le dernier échantillon et le statut normal.
Contre-test · Couper le pair de qualification ou pointer le mauvais stratum.
Persistance · Attendre acquisition puis comparer la source réellement sélectionnée. [Point d’entrée](../projects/P16-time-synchronization/scripts/validate-after-reboot.sh)

## D07.05 · Installer et mettre à jour des paquets depuis CDN, dépôt distant ou fichier local

**P07 · partial · RHEL 10 NOT_TESTED.** P07 sépare fichier local, dépôt signé et CDN. Le correcteur vérifie NEVRA, signature, intégrité et historique exact.

[Théorie](../projects/P07-rpm-repository/01-theory.md) · [Référence](../projects/P07-rpm-repository/02-command-reference.md) · [Guidé](../projects/P07-rpm-repository/03-guided-lab.md) · [Autonome](../projects/P07-rpm-repository/04-independent-lab.md) · [Challenge](../projects/P07-rpm-repository/08-challenge.md) · [Incidents](../projects/P07-rpm-repository/05-troubleshooting.md) · [Corrigé](../projects/P07-rpm-repository/solutions/solution.md) · [Assertions](../projects/P07-rpm-repository/scripts/validate.sh) · [Observations](../projects/P07-rpm-repository/tests/README.md)

Jeux relus P07-G01, P07-E01, P07-C01, incidents P07-I01, P07-I02. Assertions P07-A02, P07-A03, P07-A04.
Tests positifs T-P07-CONFIG, T-P07-CANDIDATE. Tests négatifs T-P07-CONFIG, T-P07-CANDIDATE. Observations P07-M01, P07-M02.
Examen EX02 EX05 EX06 EX07 EX08 · EX02-C16, EX02-C17, EX02-C18, EX05-C29, EX05-C30, EX05-C31, EX06-C24, EX06-C25, EX06-C26, EX07-C27, EX07-C28, EX07-C29, EX08-C27, EX08-C28, EX08-C29.

Nominal · Capturer transactions du fichier, de la mise à jour et du canal CDN séparé.
Contre-test · Installer la même version depuis un autre dépôt ou citer un ID antérieur.
Persistance · Comparer RPM après reboot, conserver les transactions d’origine séparées. [Point d’entrée](../projects/P07-rpm-repository/scripts/validate-after-reboot.sh)

## D07.06 · Modifier le chargeur de démarrage

**P14 · partial · RHEL 10 NOT_TESTED.** P14 distingue configuration BLS/grubby et /proc/cmdline. Le moteur ne confond plus la déclaration avant reboot avec le résultat attendu après.

[Théorie](../projects/P14-boot-recovery/01-theory.md) · [Référence](../projects/P14-boot-recovery/02-command-reference.md) · [Guidé](../projects/P14-boot-recovery/03-guided-lab.md) · [Autonome](../projects/P14-boot-recovery/04-independent-lab.md) · [Challenge](../projects/P14-boot-recovery/08-challenge.md) · [Incidents](../projects/P14-boot-recovery/05-troubleshooting.md) · [Corrigé](../projects/P14-boot-recovery/solutions/solution.md) · [Assertions](../projects/P14-boot-recovery/scripts/validate.sh) · [Observations](../projects/P14-boot-recovery/tests/README.md)

Jeux relus P14-G05, P14-E05, P14-C01, incidents P14-I01, P14-I02. Assertions P14-A04, P14-A05.
Tests positifs T-P14-CMDLINE. Tests négatifs T-P14-CMDLINE. Observations P14-M01, P14-M02.
Examen EX05 EX08 · EX05-C32, EX08-C30.

Nominal · Relever la ligne configurée puis l’argument effectif dans le noyau démarré.
Contre-test · Modifier une autre entrée BLS ou ne jamais redémarrer.
Persistance · Comparer l’entrée attendue et la ligne de commande de ce boot. [Point d’entrée](../projects/P14-boot-recovery/scripts/validate-after-reboot.sh)

## D08.01 · Configurer des adresses IPv4 et IPv6

**P21 · partial · RHEL 10 NOT_TESTED.** P21 vérifie l’interface unique et la configuration active. Une mauvaise adresse est un échec local en examen, les sondes restent bornées.

[Théorie](../projects/P21-network-configuration/01-theory.md) · [Référence](../projects/P21-network-configuration/02-command-reference.md) · [Guidé](../projects/P21-network-configuration/03-guided-lab.md) · [Autonome](../projects/P21-network-configuration/04-independent-lab.md) · [Challenge](../projects/P21-network-configuration/08-challenge.md) · [Incidents](../projects/P21-network-configuration/05-troubleshooting.md) · [Corrigé](../projects/P21-network-configuration/solutions/solution.md) · [Assertions](../projects/P21-network-configuration/scripts/validate.sh) · [Observations](../projects/P21-network-configuration/tests/README.md)

Jeux relus P21-G01, P21-E01, P21-C01, incidents P21-I01, P21-I02. Assertions P21-A01, P21-A02, P21-A03, P21-A07, P21-A08.
Tests positifs T-P21-NETWORK. Tests négatifs T-P21-NETWORK. Observations P21-M01, P21-M02.
Examen EX04 EX05 EX07 · EX04-C01, EX05-C33, EX07-C30.

Nominal · Associer le profil double pile à la carte attestée et mesurer son état.
Contre-test · Tester mauvais préfixe, adresse secondaire ou passerelle inattendue.
Persistance · Relire profil actif, routes et valeurs, puis tester depuis le pair. [Point d’entrée](../projects/P21-network-configuration/scripts/validate-after-reboot.sh)

## D08.02 · Configurer la résolution de noms d’hôtes

**P21 · partial · RHEL 10 NOT_TESTED.** P21 recoupe le DNS direct, NSS et le nom de la VM. hosts ne doit pas masquer le résultat.

[Théorie](../projects/P21-network-configuration/01-theory.md) · [Référence](../projects/P21-network-configuration/02-command-reference.md) · [Guidé](../projects/P21-network-configuration/03-guided-lab.md) · [Autonome](../projects/P21-network-configuration/04-independent-lab.md) · [Challenge](../projects/P21-network-configuration/08-challenge.md) · [Incidents](../projects/P21-network-configuration/05-troubleshooting.md) · [Corrigé](../projects/P21-network-configuration/solutions/solution.md) · [Assertions](../projects/P21-network-configuration/scripts/validate.sh) · [Observations](../projects/P21-network-configuration/tests/README.md)

Jeux relus P21-G01, P21-E01, P21-C01, incidents P21-I01, P21-I02. Assertions P21-A04, P21-A05.
Tests positifs T-P21-NETWORK. Tests négatifs T-P21-NETWORK. Observations P21-M01, P21-M02.
Examen EX04 EX06 EX08 · EX04-C02, EX06-C27, EX08-C31.

Nominal · Comparer A, AAAA et résultats NSS avec le pair DNS approuvé.
Contre-test · Introduire une entrée hosts concurrente ou un DNS incorrect dans un clone.
Persistance · Vérifier la résolution après réactivation automatique du profil. [Point d’entrée](../projects/P21-network-configuration/scripts/validate-after-reboot.sh)

## D08.03 · Activer les services réseau au démarrage

**P21 · partial · RHEL 10 NOT_TESTED.** P21 et P12 séparent activation, disponibilité et mesure de pair double pile.

[Théorie](../projects/P21-network-configuration/01-theory.md) · [Référence](../projects/P21-network-configuration/02-command-reference.md) · [Guidé](../projects/P21-network-configuration/03-guided-lab.md) · [Autonome](../projects/P21-network-configuration/04-independent-lab.md) · [Challenge](../projects/P21-network-configuration/08-challenge.md) · [Incidents](../projects/P21-network-configuration/05-troubleshooting.md) · [Corrigé](../projects/P21-network-configuration/solutions/solution.md) · [Assertions](../projects/P21-network-configuration/scripts/validate.sh) · [Observations](../projects/P21-network-configuration/tests/README.md)

Jeux relus P21-G01, P21-E01, P21-C01, incidents P21-I01, P21-I02. Assertions P21-A06, P21-A07, P21-A08.
Tests positifs T-P21-NETWORK. Tests négatifs T-P21-NETWORK. Observations P21-M01, P21-M02.
Examen EX04 EX05 EX08 · EX04-C03, EX04-C04, EX05-C34, EX05-C35, EX08-C32, EX08-C33.

Nominal · Vérifier l’activation et le véritable service depuis le rôle approuvé.
Contre-test · Laisser service actif mais non enabled ou lié à loopback.
Persistance · Répéter accès après reboot sans intervention. [Point d’entrée](../projects/P21-network-configuration/scripts/validate-after-reboot.sh)

## D08.04 · Restreindre l’accès réseau avec firewalld

**P22 · partial · RHEL 10 NOT_TESTED.** P22 vérifie sources, familles et zone. Le correcteur refuse une socket ouverte même sans bannière pour le pair interdit.

[Théorie](../projects/P22-ssh-firewall/01-theory.md) · [Référence](../projects/P22-ssh-firewall/02-command-reference.md) · [Guidé](../projects/P22-ssh-firewall/03-guided-lab.md) · [Autonome](../projects/P22-ssh-firewall/04-independent-lab.md) · [Challenge](../projects/P22-ssh-firewall/08-challenge.md) · [Incidents](../projects/P22-ssh-firewall/05-troubleshooting.md) · [Corrigé](../projects/P22-ssh-firewall/solutions/solution.md) · [Assertions](../projects/P22-ssh-firewall/scripts/validate.sh) · [Observations](../projects/P22-ssh-firewall/tests/README.md)

Jeux relus P22-G01, P22-E01, P22-C01, incidents P22-I01, P22-I02. Assertions P22-A01, P22-A02, P22-A08, P22-A09, P22-A10, P22-A11.
Tests positifs T-P22-POLICY, T-P22-SSH, T-P22-ENTRY. Tests négatifs T-P22-POLICY, T-P22-SSH, T-P22-ENTRY. Observations P22-M01, P22-M02.
Examen EX04 EX06 EX07 · EX04-C05, EX06-C28, EX07-C31.

Nominal · Vérifier firewalld et tester deux familles depuis deux sources.
Contre-test · Ouvrir IPv6 par mégarde ou appliquer une règle seulement runtime.
Persistance · Comparer décisions et règle effective sans reconfiguration. [Point d’entrée](../projects/P22-ssh-firewall/scripts/validate-after-reboot.sh)

## D09.01 · Créer, modifier et supprimer des utilisateurs locaux

**P04 · partial · RHEL 10 NOT_TESTED.** P04 contrôle comptes, UID, home et shell. Le cycle création, modification et suppression nécessite un témoin humain.

[Théorie](../projects/P04-users-groups/01-theory.md) · [Référence](../projects/P04-users-groups/02-command-reference.md) · [Guidé](../projects/P04-users-groups/03-guided-lab.md) · [Autonome](../projects/P04-users-groups/04-independent-lab.md) · [Challenge](../projects/P04-users-groups/08-challenge.md) · [Incidents](../projects/P04-users-groups/05-troubleshooting.md) · [Corrigé](../projects/P04-users-groups/solutions/solution.md) · [Assertions](../projects/P04-users-groups/scripts/validate.sh) · [Observations](../projects/P04-users-groups/tests/README.md)

Jeux relus P04-G01, P04-E01, P04-C01, incidents P04-I01. Assertions P04-A03, P04-A04, P04-A05, P04-A06, P04-A11.
Tests positifs observation réelle en attente. Tests négatifs observation réelle en attente. Observations P04-M01.
Examen EX01 EX05 EX07 · EX01-C15, EX05-C36, EX07-C32.

Nominal · Créer une identité et montrer UID, home et session.
Contre-test · Conserver le compte obsolete ou introduire un UID différent.
Persistance · Relire l’identité et le home après démarrage. [Point d’entrée](../projects/P04-users-groups/scripts/validate-after-reboot.sh)

## D09.02 · Changer les mots de passe et régler leur vieillissement

**P04 · partial · RHEL 10 NOT_TESTED.** P04 lit les valeurs d’âge et le résultat de renouvellement. Les secrets ne figurent pas dans les preuves.

[Théorie](../projects/P04-users-groups/01-theory.md) · [Référence](../projects/P04-users-groups/02-command-reference.md) · [Guidé](../projects/P04-users-groups/03-guided-lab.md) · [Autonome](../projects/P04-users-groups/04-independent-lab.md) · [Challenge](../projects/P04-users-groups/08-challenge.md) · [Incidents](../projects/P04-users-groups/05-troubleshooting.md) · [Corrigé](../projects/P04-users-groups/solutions/solution.md) · [Assertions](../projects/P04-users-groups/scripts/validate.sh) · [Observations](../projects/P04-users-groups/tests/README.md)

Jeux relus P04-G01, P04-E01, P04-C01, incidents P04-I01. Assertions P04-A13.
Tests positifs T-P04-AGE. Tests négatifs T-P04-AGE. Observations P04-M03.
Examen EX01 EX06 EX08 · EX01-C16, EX06-C29, EX08-C34.

Nominal · Vérifier minimum, maximum, avertissement et état non verrouillé.
Contre-test · Modifier une seule échéance ou utiliser un compte verrouillé.
Persistance · Comparer la politique avec chage et une nouvelle session. [Point d’entrée](../projects/P04-users-groups/scripts/validate-after-reboot.sh)

## D09.03 · Gérer groupes locaux et adhésions

**P04 · partial · RHEL 10 NOT_TESTED.** P04 et l’examen contrôlent groupes primaires et supplémentaires. Une session ancienne peut garder son jeu de groupes.

[Théorie](../projects/P04-users-groups/01-theory.md) · [Référence](../projects/P04-users-groups/02-command-reference.md) · [Guidé](../projects/P04-users-groups/03-guided-lab.md) · [Autonome](../projects/P04-users-groups/04-independent-lab.md) · [Challenge](../projects/P04-users-groups/08-challenge.md) · [Incidents](../projects/P04-users-groups/05-troubleshooting.md) · [Corrigé](../projects/P04-users-groups/solutions/solution.md) · [Assertions](../projects/P04-users-groups/scripts/validate.sh) · [Observations](../projects/P04-users-groups/tests/README.md)

Jeux relus P04-G01, P04-E01, P04-C01, incidents P04-I01. Assertions P04-A01, P04-A02, P04-A07, P04-A08, P04-A09, P04-A10, P04-A12.
Tests positifs T-P04-GROUPS. Tests négatifs T-P04-GROUPS. Observations P04-M01.
Examen EX01 EX05 EX08 · EX01-C17, EX05-C37, EX08-C35.

Nominal · Créer le groupe et rouvrir une session pour relire id.
Contre-test · Ajouter wheel ou un groupe non demandé.
Persistance · Confirmer les groupes depuis un nouveau login. [Point d’entrée](../projects/P04-users-groups/scripts/validate-after-reboot.sh)

## D09.04 · Configurer l’accès privilégié

**P04 · partial · RHEL 10 NOT_TESTED.** P04 liste la politique effective sudo. Le test de lot 8 refuse une deuxième commande qui laisse id interdit.

[Théorie](../projects/P04-users-groups/01-theory.md) · [Référence](../projects/P04-users-groups/02-command-reference.md) · [Guidé](../projects/P04-users-groups/03-guided-lab.md) · [Autonome](../projects/P04-users-groups/04-independent-lab.md) · [Challenge](../projects/P04-users-groups/08-challenge.md) · [Incidents](../projects/P04-users-groups/05-troubleshooting.md) · [Corrigé](../projects/P04-users-groups/solutions/solution.md) · [Assertions](../projects/P04-users-groups/scripts/validate.sh) · [Observations](../projects/P04-users-groups/tests/README.md)

Jeux relus P04-G01, P04-E01, P04-C01, incidents P04-I02. Assertions P04-A14, P04-A15, P04-A16, P04-A17, P04-A18, P04-A19, P04-A20.
Tests positifs T-P04-SUDO. Tests négatifs T-P04-SUDO. Observations P04-M04.
Examen EX01 EX06 EX07 · EX01-C18, EX06-C30, EX07-C33.

Nominal · Comparer la liste complète, les groupes et la commande autorisée.
Contre-test · Ajouter une délégation indépendante ou un wildcard.
Persistance · Vérifier politique, groupe et refus depuis une nouvelle session. [Point d’entrée](../projects/P04-users-groups/scripts/validate-after-reboot.sh)

## D10.01 · Configurer le pare-feu local avec firewalld

**P22 · partial · RHEL 10 NOT_TESTED.** P22 confronte règles runtime et permanentes et la zone de la vraie carte.

[Théorie](../projects/P22-ssh-firewall/01-theory.md) · [Référence](../projects/P22-ssh-firewall/02-command-reference.md) · [Guidé](../projects/P22-ssh-firewall/03-guided-lab.md) · [Autonome](../projects/P22-ssh-firewall/04-independent-lab.md) · [Challenge](../projects/P22-ssh-firewall/08-challenge.md) · [Incidents](../projects/P22-ssh-firewall/05-troubleshooting.md) · [Corrigé](../projects/P22-ssh-firewall/solutions/solution.md) · [Assertions](../projects/P22-ssh-firewall/scripts/validate.sh) · [Observations](../projects/P22-ssh-firewall/tests/README.md)

Jeux relus P22-G01, P22-E01, P22-C01, incidents P22-I01, P22-I02. Assertions P22-A01, P22-A02, P22-A03, P22-A04.
Tests positifs T-P22-POLICY, T-P22-SSH, T-P22-ENTRY. Tests négatifs T-P22-POLICY, T-P22-SSH, T-P22-ENTRY. Observations P22-M01, P22-M02.
Examen EX04 EX05 EX08 · EX04-C06, EX05-C38, EX08-C36.

Nominal · Vérifier l’association et le port dans les deux états.
Contre-test · Placer la règle dans une autre zone ou seulement en runtime.
Persistance · Rejouer la requête depuis le vrai pair. [Point d’entrée](../projects/P22-ssh-firewall/scripts/validate-after-reboot.sh)

## D10.02 · Gérer les permissions par défaut des fichiers

**P05 · partial · RHEL 10 NOT_TESTED.** P05 distingue mode existant et umask de session. Le moteur crée de nouveaux objets en compte ordinaire.

[Théorie](../projects/P05-permissions/01-theory.md) · [Référence](../projects/P05-permissions/02-command-reference.md) · [Guidé](../projects/P05-permissions/03-guided-lab.md) · [Autonome](../projects/P05-permissions/04-independent-lab.md) · [Challenge](../projects/P05-permissions/08-challenge.md) · [Incidents](../projects/P05-permissions/05-troubleshooting.md) · [Corrigé](../projects/P05-permissions/solutions/solution.md) · [Assertions](../projects/P05-permissions/scripts/validate.sh) · [Observations](../projects/P05-permissions/tests/README.md)

Jeux relus P05-G01, P05-E01, P05-C01, incidents P05-I02. Assertions P05-A06.
Tests positifs T-P05-MODE, T-P05-CLEANUP. Tests négatifs T-P05-MODE, T-P05-CLEANUP. Observations P05-M01.
Examen EX01 EX04 EX06 EX07 · EX01-C19, EX04-C07, EX06-C31, EX07-C34.

Nominal · Mesurer masque 0027 et les modes de deux nouveaux objets.
Contre-test · Prédéfinir les anciens modes et ouvrir une session au mauvais masque.
Persistance · Recréer des objets sous une nouvelle session après reboot. [Point d’entrée](../projects/P05-permissions/scripts/validate-after-reboot.sh)

## D10.03 · Configurer l’authentification SSH par clé

**P22 · partial · RHEL 10 NOT_TESTED.** P22 vérifie empreinte indépendante et mauvaise clé des deux familles. Le test du point d’entrée couvre le passage exact des arguments.

[Théorie](../projects/P22-ssh-firewall/01-theory.md) · [Référence](../projects/P22-ssh-firewall/02-command-reference.md) · [Guidé](../projects/P22-ssh-firewall/03-guided-lab.md) · [Autonome](../projects/P22-ssh-firewall/04-independent-lab.md) · [Challenge](../projects/P22-ssh-firewall/08-challenge.md) · [Incidents](../projects/P22-ssh-firewall/05-troubleshooting.md) · [Corrigé](../projects/P22-ssh-firewall/solutions/solution.md) · [Assertions](../projects/P22-ssh-firewall/scripts/validate.sh) · [Observations](../projects/P22-ssh-firewall/tests/README.md)

Jeux relus P22-G01, P22-E01, P22-C01, incidents P22-I01, P22-I02. Assertions P22-A05, P22-A06, P22-A07, P22-A08, P22-A09.
Tests positifs T-P22-POLICY, T-P22-SSH, T-P22-ENTRY. Tests négatifs T-P22-POLICY, T-P22-SSH, T-P22-ENTRY. Observations P22-M01, P22-M02.
Examen EX04 EX05 EX07 · EX04-C08, EX05-C39, EX07-C35.

Nominal · Tester clé approuvée puis témoin refusé sans repli.
Contre-test · Utiliser mauvaise clé ou autoriser les deux clés accidentellement.
Persistance · Rejouer depuis server02 après reboot. [Point d’entrée](../projects/P22-ssh-firewall/scripts/validate-after-reboot.sh)

## D10.04 · Régler SELinux sur enforcing et permissive

**P23 · partial · RHEL 10 NOT_TESTED.** P23 sépare modes, observation AVC et état final. Le geste permissif est manuel et borné au laboratoire isolé.

[Théorie](../projects/P23-selinux-fundamentals/01-theory.md) · [Référence](../projects/P23-selinux-fundamentals/02-command-reference.md) · [Guidé](../projects/P23-selinux-fundamentals/03-guided-lab.md) · [Autonome](../projects/P23-selinux-fundamentals/04-independent-lab.md) · [Challenge](../projects/P23-selinux-fundamentals/08-challenge.md) · [Incidents](../projects/P23-selinux-fundamentals/05-troubleshooting.md) · [Corrigé](../projects/P23-selinux-fundamentals/solutions/solution.md) · [Assertions](../projects/P23-selinux-fundamentals/scripts/validate.sh) · [Observations](../projects/P23-selinux-fundamentals/tests/README.md)

Jeux relus P23-G01, P23-E01, P23-C01, incidents P23-I01, P23-I02. Assertions P23-A01, P23-A02.
Tests positifs T-SELINUX-OBS, T-EXAM-AVC. Tests négatifs T-SELINUX-OBS, T-EXAM-AVC. Observations P23-M01, P23-M02.
Examen EX04 EX06 EX08 · EX04-C09, EX04-C14, EX06-C32, EX06-C35, EX08-C37, EX08-C40.

Nominal · Observer changement puis retour à enforcing dans la même fenêtre.
Contre-test · Présenter ancien AVC, autre inode ou fichier de boot divergent.
Persistance · Vérifier mode final sans commande corrective. [Point d’entrée](../projects/P23-selinux-fundamentals/scripts/validate-after-reboot.sh)

## D10.05 · Lister et identifier les contextes de fichiers et processus

**P23 · partial · RHEL 10 NOT_TESTED.** P23/P24 lient processus réel, PID et fichier. L’étiquette seule est insuffisante.

[Théorie](../projects/P23-selinux-fundamentals/01-theory.md) · [Référence](../projects/P23-selinux-fundamentals/02-command-reference.md) · [Guidé](../projects/P23-selinux-fundamentals/03-guided-lab.md) · [Autonome](../projects/P23-selinux-fundamentals/04-independent-lab.md) · [Challenge](../projects/P23-selinux-fundamentals/08-challenge.md) · [Incidents](../projects/P23-selinux-fundamentals/05-troubleshooting.md) · [Corrigé](../projects/P23-selinux-fundamentals/solutions/solution.md) · [Assertions](../projects/P23-selinux-fundamentals/scripts/validate.sh) · [Observations](../projects/P23-selinux-fundamentals/tests/README.md)

Jeux relus P23-G01, P23-E01, P23-C01, incidents P23-I01, P23-I02. Assertions P23-A03, P23-A04, P23-A08.
Tests positifs T-SELINUX-OBS, T-EXAM-AVC. Tests négatifs T-SELINUX-OBS, T-EXAM-AVC. Observations P23-M01, P23-M02.
Examen EX04 EX05 EX07 · EX04-C10, EX05-C40, EX07-C36.

Nominal · Comparer domaine httpd_t et type ciblé sur les objets de la requête.
Contre-test · Présenter un processus tiers ou un autre fichier de même nom.
Persistance · Vérifier domaine et objet après démarrage du vrai service. [Point d’entrée](../projects/P23-selinux-fundamentals/scripts/validate-after-reboot.sh)

## D10.06 · Restaurer les contextes de fichiers par défaut

**P23 · partial · RHEL 10 NOT_TESTED.** P23 compare contexte réel et politique de chemin. Le test négatif couvre la correction temporaire.

[Théorie](../projects/P23-selinux-fundamentals/01-theory.md) · [Référence](../projects/P23-selinux-fundamentals/02-command-reference.md) · [Guidé](../projects/P23-selinux-fundamentals/03-guided-lab.md) · [Autonome](../projects/P23-selinux-fundamentals/04-independent-lab.md) · [Challenge](../projects/P23-selinux-fundamentals/08-challenge.md) · [Incidents](../projects/P23-selinux-fundamentals/05-troubleshooting.md) · [Corrigé](../projects/P23-selinux-fundamentals/solutions/solution.md) · [Assertions](../projects/P23-selinux-fundamentals/scripts/validate.sh) · [Observations](../projects/P23-selinux-fundamentals/tests/README.md)

Jeux relus P23-G01, P23-E01, P23-C01, incidents P23-I01, P23-I02. Assertions P23-A05, P23-A06, P23-A07, P23-A08.
Tests positifs T-SELINUX-OBS, T-EXAM-AVC. Tests négatifs T-SELINUX-OBS, T-EXAM-AVC. Observations P23-M01, P23-M02.
Examen EX04 EX06 EX08 · EX04-C11, EX06-C33, EX08-C38.

Nominal · Relire la règle de chemin et le type effectif du fichier.
Contre-test · Fixer un type à la main sans politique persistante.
Persistance · Relire matchpathcon et contexte après reboot. [Point d’entrée](../projects/P23-selinux-fundamentals/scripts/validate-after-reboot.sh)

## D10.07 · Gérer les étiquettes SELinux des ports

**P24 · partial · RHEL 10 NOT_TESTED.** P24 lie type de port, processus Apache et réponse en enforcing. Les tests génériques ne remplacent pas la politique RHEL.

[Théorie](../projects/P24-selinux-web-server/01-theory.md) · [Référence](../projects/P24-selinux-web-server/02-command-reference.md) · [Guidé](../projects/P24-selinux-web-server/03-guided-lab.md) · [Autonome](../projects/P24-selinux-web-server/04-independent-lab.md) · [Challenge](../projects/P24-selinux-web-server/08-challenge.md) · [Incidents](../projects/P24-selinux-web-server/05-troubleshooting.md) · [Corrigé](../projects/P24-selinux-web-server/solutions/solution.md) · [Assertions](../projects/P24-selinux-web-server/scripts/validate.sh) · [Observations](../projects/P24-selinux-web-server/tests/README.md)

Jeux relus P24-G01, P24-E01, P24-C01, incidents P24-I01, P24-I02. Assertions P24-A01, P24-A02, P24-A03, P24-A04, P24-A05, P24-A08, P24-A09, P24-A10, P24-A11.
Tests positifs T-SELINUX-OBS, T-P24-HTTP. Tests négatifs T-SELINUX-OBS, T-P24-HTTP. Observations P24-M01, P24-M02.
Examen EX04 EX05 EX08 · EX04-C12, EX05-C41, EX08-C39.

Nominal · Vérifier mapping http_port_t et HTTP depuis le pair prévu.
Contre-test · Faire répondre le mauvais service ou conserver SELinux permissif.
Persistance · Rejouer port, domaine et vraie requête sans intervention. [Point d’entrée](../projects/P24-selinux-web-server/scripts/validate-after-reboot.sh)

## D10.08 · Modifier la politique SELinux au moyen de booléens

**P24 · partial · RHEL 10 NOT_TESTED.** P24 exige booléen ciblé, état permanent et refus d’un accès distinct. La différence de comportement RHEL reste à qualifier.

[Théorie](../projects/P24-selinux-web-server/01-theory.md) · [Référence](../projects/P24-selinux-web-server/02-command-reference.md) · [Guidé](../projects/P24-selinux-web-server/03-guided-lab.md) · [Autonome](../projects/P24-selinux-web-server/04-independent-lab.md) · [Challenge](../projects/P24-selinux-web-server/08-challenge.md) · [Incidents](../projects/P24-selinux-web-server/05-troubleshooting.md) · [Corrigé](../projects/P24-selinux-web-server/solutions/solution.md) · [Assertions](../projects/P24-selinux-web-server/scripts/validate.sh) · [Observations](../projects/P24-selinux-web-server/tests/README.md)

Jeux relus P24-G01, P24-E01, P24-C01, incidents P24-I01, P24-I02. Assertions P24-A01, P24-A06, P24-A07, P24-A12, P24-A13, P24-A14, P24-A15.
Tests positifs T-SELINUX-OBS, T-P24-HTTP. Tests négatifs T-SELINUX-OBS, T-P24-HTTP. Observations P24-M01, P24-M02.
Examen EX04 EX06 EX07 · EX04-C13, EX06-C34, EX07-C37.

Nominal · Comparer relais allumé et éteint avec le même backend et un refus témoin.
Contre-test · Configurer seulement la valeur runtime ou autoriser la permission générale.
Persistance · Après reboot comparer la valeur effective et les trois réponses. [Point d’entrée](../projects/P24-selinux-web-server/scripts/validate-after-reboot.sh)
