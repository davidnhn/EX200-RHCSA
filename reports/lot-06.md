# Lot 6 — Réseau, confinement et diagnostic

Livraison du 6 décembre 2026 à partir de 4de3a0d, après la revue du lot 5. [Catalogue](../projects/README.md)

| Projet | Objectifs | Exercices et contrôle réel attendu |
| --- | --- | --- |
| P21 | D08.01–D08.03 | Profils NetworkManager double pile, identité de carte, NSS et DNS direct, activation et bannière depuis le pair. Le prévol P00 reste applicable. |
| P22 | D08.04, D10.01, D10.03 | Pin SSH obtenu en console, clé correcte et clé témoin, firewalld runtime/permanent et filtres de deux sources en IPv4 et IPv6. |
| P23 | D10.04–D10.06 | Mode courant et déclaré, type du témoin et domaine du processus, AVC et réparation par contexte conforme. |
| P24 | D10.07–D10.08 | Apache en domaine httpd_t, type de port, contenu sous /srv, relais inverse interne, booléen ciblé et maintien du refus. |
| P25 | Révision transversale | Trois scénarios indépendants, méthode de diagnostic, injection bornée d’une unité de lab et contrôles sans remédiation. Les preuves de stockage réutilisent la qualification de P19. |

## Audit des 62 objectifs

| Niveau | Nombre | Lecture du résultat |
| --- | ---: | --- |
| Cartographié | 62 | Identifiant stable, projet responsable et examen de destination dans le registre. |
| Exercice concret | 62 | Manifeste, guidé, autonome, challenge, incidents et références de tests contrôlés. |
| Implémenté | 12 | Artefacts et contrôles exécutés au niveau prévu par le registre. |
| Partiel | 50 | Artefacts pédagogiques disponibles, recette fonctionnelle ou observation identifiée en attente. |
| Planifié sans exercice | 0 | Le contrôle de livraison échoue si un objectif officiel reste sans entrée pédagogique lorsque P25 est livré. |
| Vérifié sur RHEL 10 | 0 | Aucune preuve de recette RHEL 10 n’est déclarée dans les manifestes. |

Les 26 projets P00 à P25 ont été confrontés au catalogue, aux prérequis, aux chemins et aux liens relatifs. Le contrôle vérifie les références des exercices, observations, assertions et cas Bats des 62 objectifs. P00 prépare la qualification et P25 réutilise des objectifs existants, sans responsabilité officielle nouvelle. Les huit examens restent à produire au lot 7. [Matrice et attributions](../docs/objectives-matrix.md)

Pour préparer les sujets du lot 7, les exercices suivants demandent encore une preuve ou une observation de jury avant d’être utilisés comme barème autonome :

- D01.07 et D01.11. Le résultat d’un fichier ou la disponibilité d’un manuel peuvent être vus par un test. Le chemin interactif de l’éditeur et la recherche d’information en mode hors ligne doivent être observés.
- D01.04, D02.01–D02.04 et D07.05. Rejouer transferts avec deux véritables identités, transactions à caches vierges, Flatpak dans les deux portées et CDN connecté autorisé.
- D04.01–D04.03, D07.03 et D07.06. Recueillir vraies preuves de console, récupération, contexte, paramètre noyau et reprise.
- D05.01–D06.04. Vérifier l’identité entière de la chaîne de stockage, les mutations autorisées séparément, les secteurs et formats, l’intégrité après croissance, les vrais déclenchements et la persistance.
- D08.01–D08.04 et D10.01, D10.03–D10.08. Obtenir les vraies réponses des pairs et des deux familles, et les AVC et effets du domaine Apache en enforcing.

## Corrections résiduelles et limites

- **Stockage.** Comparaison des UUID, PARTUUID et LABEL parmi les périphériques visibles, contrôle de préservation des entrées fstab préexistantes, procédure de découverte LVM et atelier vgreduce sur PV vide. Les formats réels lsblk, findmnt, wipefs, pvs, vgs et lvs et la couverture de system.devices restent à relever sur l’invité. [Qualification](../docs/storage-qualification.md)
- **Chaîne de confiance.** Les points d’entrée de stockage et du lot 6 demandant root exigent la copie protégée. La garde contrôle le chemin, les propriétaires et modes de l’arbre. Elle suppose une installation approuvée depuis un arbre dont la provenance a été vérifiée. Le compte ordinaire conserve ses propres clés et les lecteurs de preuves ne sourcent pas les données. [Copie revue](../docs/trusted-lab-code.md)
- **NFS et autofs.** Le répertoire des sondes est vérifié sur l’identité du montage et ouvert sans suivi de lien symbolique. Les écritures sont temporaires et limitées au dossier approuvé. Le relevé côté infra01 confronte exports effectifs et identités numériques. La séquence autofs vérifie la carte résolue, une preuve initiale sur le même boot, l’expiration et le redéclenchement. La documentation distingue le délai client de l’attente noyau avec NFS hard. [Recette NFS/autofs](../projects/P20-nfs-autofs/tests/README.md)

## Contrôles de livraison

| Contexte | Exécution | Résultat et portée |
| --- | --- | --- |
| Windows | Python, registres, manifestes, YAML, Markdown et génération des vues | PASS. 22 tests Python, 28 fichiers YAML et décompte vérifié des 62 objectifs. |
| WSL Ubuntu 24.04 | ShellCheck, shfmt et Bats | PASS. 97 scripts analysés, 49 tests Bats réussis, dont huit nouveaux. Les cas du lot couvrent les collisions de stockage, la préservation fstab, le pin SSH, les deux familles, les types, les ports, les refus et les preuves autofs. |
| WSL, boucle locale et espace temporaire | Vraie connexion du client HTTP de test et vérification des descripteurs du répertoire de sondes | PASS. Les mécanismes de lecture et les effets sur les fichiers témoins sont testés hors RHEL. |
| VM EX200 | Stockage, NetworkManager, DNS, vrais rôles SSH/firewalld, SELinux, Apache, NFS/autofs, reprise et restauration | NOT_TESTED. Le formatage, les changements système et les scénarios d’incident n’ont pas été exécutés. |

## Qualification et opérations restantes

VirtualBox 7.2.0r170228 indique zéro VM active. EX200-server01, EX200-server02 et EX200-infra01 sont éteintes, en EFI, avec deux vCPU et deux Gio chacune sur rhcsa-lab et lecteurs SATA 3 vides. Aucun ISO RHEL 10 dans le catalogue DVD VirtualBox, à la racine du dépôt ou dans Téléchargements. Le poste disposait de 15,73 Gio de RAM totale, 1,89 Gio de RAM libre et 114,75 Gio de disque libre sur C:. Aucun réglage d’hyperviseur ou d’invité et aucun périphérique bloc n’ont été modifiés.

1. Obtenir l’ISO DVD officielle et son SHA-256 hors dépôt, libérer de la mémoire, puis installer et qualifier server01 en console. Procéder progressivement avec server02 et infra01, en préservant les environnements RHCE. [Procédure](../docs/qualification-rhel10.md)
2. Vérifier le réseau interne sans passerelle, préparer la copie de cours revue, qualifier les deux VDI d’exercice et restaurer le snapshot dans une séance contrôlée. Relever les formats des outils installés avant toute mutation. [Stockage](../docs/storage-qualification.md)
3. Rejouer les cas positifs et négatifs dans les VM. Pour les lots 5 et 6, conserver preuves avant/après reboot, sondes des deux familles, identités séparées, refus AVC et traces d’expiration distinctes. Les secrets, identités privées, binaires et médias RHEL restent hors dépôt.
4. Faire la revue indépendante du lot 6 avant de commencer le lot 7. [Workflow GitHub Actions](https://github.com/davidnhn/EX200-RHCSA/actions/workflows/curriculum.yml)
