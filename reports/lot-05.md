# Lot 5 — Stockage et montages

Livraison du 6 décembre 2026 à partir de 4efc539, après la revue du lot 4. Le parcours garde 62 objectifs, dont 12 implémentés, 39 partiels et 11 planifiés. Aucun objectif n’a encore un statut rhel10_verified. [Catalogue](../projects/README.md) · [Matrice](../docs/objectives-matrix.md)

| Projet | Objectifs | Artefacts disponibles et recette restante |
| --- | --- | --- |
| P17 | D05.01, D06.01 | Trois jeux GPT, VFAT, ext4 et XFS, contrôle géométrie, signatures et montages. Observer création, retrait, lecture/écriture et démontage sur les disques qualifiés. |
| P18 | D05.02–D05.04, D06.04 | Deux PV, VG et LV linéaires, extensions XFS et ext4, contrôle d’empreintes. Observer les retraits d’objets dédiés, la capacité réellement gagnée et les témoins après reboot. |
| P19 | D05.05–D05.06 | Ajout de partition, LV et swap, vérification fstab et de la capacité observée. Rejouer le boot avec intégrité constatée avant toute activation manuelle. |
| P20 | D06.02–D06.03 | Exports réservés à infra01 et au client, montages NFSv4.2 et cartes autofs. Mesurer les écritures et refus, l’expiration, le déclenchement suivant et la reprise après reboot. |

Les dix objectifs du lot restent partiels. Le prévol de stockage lit les identités bloc, le graphe noyau, les signatures, les montages et swap, les rapports LVM, les descripteurs de bloc visibles et les espaces de noms de montage. Il compare un inventaire root privé et des états distincts. L’hyperviseur et l’opérateur attestent le VDI, son port, le snapshot et l’autorisation. Le prévol ne constitue pas un verrou entre lectures et mutation. [Qualification de stockage](../docs/storage-qualification.md)

## Contrôles effectués

| Contexte | Ce qui a été exécuté | Résultat et portée |
| --- | --- | --- |
| Windows | Contrôles des registres, manifestes, YAML, Markdown et suite Python | PASS. 22 tests Python, 23 fichiers YAML et vues générées cohérentes. |
| WSL Ubuntu 24.04 | ShellCheck, shfmt, Bats | PASS. 82 scripts analysés et 41 tests Bats réussis, dont huit nouveaux. Les cas ciblés refusent disque ou partition système, alias, mauvaise VM, numéro de port ou identité divergente, signature étrangère, PV/VG non conformes, LV manquant ou mal rattaché, témoin altéré, montage non autorisé, swap active et entrée fstab incohérente. |
| WSL, boucle locale | Régression de la sonde P12 | PASS. Le vrai point d’entrée distingue une connexion TCP refusée d’une connexion acceptée. Les routes et délais sont également éprouvés avec des erreurs injectées au test. Les résultats HTTP du lot 4 et les nouveaux tests TCP concernent cette boucle locale. |
| WSL et tests du dépôt | Parsage et comparaison d’entrées simulées de stockage, NFS et fstab, contrôles de boot et de garde | PASS. Les tests de données utilisent des arborescences simulées. Les seuls points d’entrée privilégiés appelés par les tests sont exercés côté refus sur une cible étrangère. |
| VM EX200 | Qualification bloc, partitionnement, formatage, LVM, montage, swap, NFS, autofs, reboot et restauration | NOT_TESTED. Aucun périphérique bloc n’a été modifié. |
| VM EX200 | Reprise automatique systemd, récupération GRUB, provenance des travaux, acquisition/perte/reprise Chrony | NOT_TESTED. Les recettes ont été détaillées et doivent être rejouées sur les versions installées. |

## Corrections du lot 4

- P11 place le contrôle du NI avant l’arrêt et ajoute un job interactif individuel avec les commandes EX200. Le pidfd, la borne de durée et le nettoyage du worker restent en place.
- P12 retire l’argument parasite de l’ancienne sonde. Le contrôle distingue le refus TCP, l’absence de route, un délai et la réponse HTTP. La recette de l’instance challenge exige le RestartSec effectif, un nouveau PID, un compteur de redémarrage accru, le journal et une réponse du pair. [Recette P12](../projects/P12-systemd-services/tests/README.md)
- P14 ajoute le scénario manuel rd.break depuis GRUB sur un clone jetable. Red Hat décrit dracut dans RHEL 10 et fournit un exemple de la séquence dans son guide RHEL 10 RISC-V. La transposition x86_64 du lab, l’accès effectif, le réétiquetage et la restauration restent à constater. [Recette GRUB](../projects/P14-boot-recovery/09-recovery-with-grub.md)
- P15 ajoute un relevé de la tâche at avant sa consommation et les propriétés effectives du timer. La recette croise les traces avec leurs lanceurs, la ligne cron concernée, les identifiants de boot et le rattrapage calendaire. [Recette P15](../projects/P15-scheduled-maintenance/tests/README.md)
- P16 précise la comparaison à faire avec les sorties CSV de la version de Chrony installée. Les observations séparent acquisition, perte et récupération et distinguent la source de lab de la référence UTC. [Recette P16](../projects/P16-time-synchronization/tests/README.md)

## État du poste et prochaines opérations

VirtualBox 7.2.0r170228 indique zéro VM active. EX200-server01 et EX200-server02 sont éteintes, en EFI, avec 2 vCPU et 2 Gio chacune. Leur carte interne utilise rhcsa-lab et le lecteur SATA 3 est vide. Aucun DVD RHEL 10 dans le registre VirtualBox, à la racine du dépôt ou dans Téléchargements. Le poste disposait de 15,73 Gio de RAM totale, 2,01 Gio libres et 115,19 Gio de disque libre sur C:. À capacité libre inchangée, il reste trop peu de marge pour démarrer un invité configuré à 2 Gio. Aucune VM ni configuration d’hyperviseur n’a été modifiée.

1. Obtenir l’ISO DVD officielle et le SHA-256 hors dépôt. Relever de nouveau les ressources et libérer de la mémoire, puis installer EX200-server01 en console et qualifier RHEL 10. Préserver les VM RHCE. [Qualification du socle](../docs/qualification-rhel10.md)
2. Relever les identités réelles des deux disques de 8 Gio, vérifier le snapshot et sa restauration sur le clone qualifié, puis remplir l’inventaire privé. Rejouer le prévol réel. Pour toute mutation irréversible, exiger la confirmation de la cible et de l’opération juste avant le geste. [Procédure de stockage](../docs/storage-qualification.md)
3. Rejouer d’abord P17 à P19 dans des séances indépendantes. Qualifier infra01 et server01 pour NFS, puis faire les essais client et l’atelier post-reboot de P20. Capturer les formats réels des outils et les preuves des deux boots.
4. Rejouer les corrections P12, P14, P15 et P16 dans les invités. Conserver les preuves, secrets, identités privées et supports Red Hat hors dépôt public.

La revue indépendante du lot 5 précède le lancement du lot 6. [Workflow GitHub Actions](https://github.com/davidnhn/EX200-RHCSA/actions/workflows/curriculum.yml)
