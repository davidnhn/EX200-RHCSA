# Référentiel officiel EX200

Fiches anglaise et française consultées le **5 décembre 2026**. La description officielle identifie RHEL 10 et un examen pratique sur des tâches d’administration. Red Hat indique que les configurations doivent persister après redémarrage, sans intervention. La fiche précise que l’accès Internet et la documentation personnelle sont exclus. Elle indique que la documentation fournie avec le produit est disponible pour la plupart de ses examens. [Fiche EX200 en anglais](https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam) · [Fiche EX200 en français](https://www.redhat.com/fr/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam)

Le parcours utilise 180 minutes pour les quatre simulations complètes. La durée du créneau EX200 sur RHEL 10 est à confirmer lors de la réservation, car les fiches publiques consultées ne l’indiquent pas. Le barème sur 300 points et la cible d’entraînement de 270 points appartiennent au laboratoire.

La relecture de la fiche anglaise le 6 décembre 2026 confirme RHEL 10 et les 62 sous-objectifs cartographiés. [Fiche publique EX200](https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam)

## Les 62 objectifs publics

Chaque sous-puce de la rubrique Objectifs correspond à un identifiant local. Les identifiants conservent l’ordre de la fiche dans chaque domaine. La matrice fournit une reformulation française et la mise en pratique prévue pour chaque ligne. Le libellé anglais tranche les ambiguïtés de traduction de la fiche française, notamment pour la swap en D05.06 et les trois sources de paquets en D07.05. [Matrice exhaustive](objectives-matrix.md)

| Domaine | Plage | Nombre | Points dont la formulation importe pour les exercices |
| --- | --- | ---: | --- |
| D01 · Outils essentiels | D01.01–D01.11 | 11 | Connexion et changement d’identité en cible multi-utilisateur, compression gzip et bzip2, utilisation de `man`, `info` et `/usr/share/doc`. |
| D02 · Logiciels | D02.01–D02.04 | 4 | Accès aux dépôts et opérations d’installation et retrait pour RPM et Flatpak. |
| D03 · Scripts shell | D03.01–D03.04 | 4 | Conditions, boucles sur entrées de fichier et de ligne de commande, paramètres et traitement des sorties. |
| D04 · Systèmes en fonctionnement | D04.01–D04.10 | 10 | Démarrage normal et manuel, récupération d’accès, CPU et mémoire, ordonnancement, TuneD, journaux, services réseau et transferts. |
| D05 · Stockage local | D05.01–D05.06 | 6 | Création et suppression sur GPT et LVM, affectation des PV, montage au boot par UUID ou label, ajout non destructif et swap. |
| D06 · Systèmes de fichiers | D06.01–D06.05 | 5 | Créer, monter, utiliser et démonter VFAT, ext4 et XFS, NFS, autofs, agrandissement de LV et correction des droits. |
| D07 · Déploiement et maintenance | D07.01–D07.06 | 6 | Les trois ordonnanceurs `at`, cron et timers systemd, activation des services et cible par défaut, client de temps, installation et mise à jour par les trois sources, chargeur de démarrage. |
| D08 · Réseau | D08.01–D08.04 | 4 | IPv4 et IPv6, résolution des noms, services au boot et restriction d’accès. |
| D09 · Utilisateurs et groupes | D09.01–D09.04 | 4 | Cycle de vie complet des comptes et groupes locaux, vieillissement des mots de passe et privilèges. |
| D10 · Sécurité | D10.01–D10.08 | 8 | Pare-feu, droits par défaut, clés SSH, modes et contextes SELinux, étiquettes de ports et booléens. |
| **Total** | | **62** | **Dix domaines.** |

## Conséquences pour le parcours

- D04.02 évalue le choix manuel d’une cible de démarrage. D07.03 évalue la cible par défaut et D07.06 la modification du chargeur. P14 prévoit une preuve propre à chaque tâche.
- D04.09 évalue la gestion opérationnelle d’un service réseau. D07.02 évalue l’activation automatique d’un service et D08.03 applique ce résultat à un service réseau accessible depuis un pair.
- D08.04 et D10.01 conservent chacun leur identifiant. Le premier scénario vérifie un accès refusé et un accès autorisé selon la source. Le second contrôle le service publié et les états runtime et permanent du pare-feu.
- D02.01 et D02.02 visent l’accès aux dépôts et le cycle de vie des RPM. D07.05 exige des exercices d’installation et de mise à jour avec CDN Red Hat, dépôt distant et fichier local. La partie CDN sera réalisée dans une séance dédiée, avec une souscription utilisable.
- La liste de RHEL 10 comporte RPM, Flatpak et timers systemd. La mention des conteneurs dans le texte de présentation de la fiche ne correspond à aucune puce de sa rubrique Objectifs. Le [comparatif versionné](rhel9-vs-rhel10.md) détaille les écarts.

## Références techniques

- Administration, réseau, stockage, paquets et SELinux pour la plateforme de référence. [Documentation RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10)
- Formations de référence pour recouper les thèmes et leur progression. [RH124](https://www.redhat.com/en/services/training/rh124-red-hat-system-administration-i) · [RH134](https://www.redhat.com/en/services/training/rh134-red-hat-system-administration-ii) · [RH199](https://www.redhat.com/en/services/training/rh199-red-hat-certified-system-administrator-rapid-track-course)
- Conditions pratiques et procédures de session. [Guide du programme de certification](https://docs.redhat.com/en/documentation/red_hat_learning_subscription/1-latest/html-single/red_hat_certification_program_guide/index)

Lors d’une nouvelle lecture du programme, comparer les formulations et les domaines ligne par ligne. Consigner les ajouts, changements et retraits, puis mettre à jour le registre et les scénarios concernés. Conserver l’identité d’une compétence déjà référencée dans des rapports.
