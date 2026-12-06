# Lot 7 · Examens blancs EX200-RHCSA

## Référentiel et couverture

Fiche EX200 consultée le 6 décembre 2026. La page décrit un examen pratique sur Red Hat Enterprise Linux 10. Les dix rubriques de la fiche ont été recoupées avec les 62 lignes du registre. Les sujets sont originaux. Les durées, les 300 points et le seuil personnel de 270 sont les paramètres de l’entraînement. [Fiche officielle EX200](https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam) · [Matrice du dépôt](../docs/objectives-matrix.md)

| Sujet | Scénario | Durée indicative | Points |
| --- | --- | ---: | ---: |
| EX01 | Transfert de registre, identités et permissions | 60 min | 300 |
| EX02 | Collecte, dépôts, scripts et services | 75 min | 300 |
| EX03 | Extension de stockage et export NFS | 90 min | 300 |
| EX04 | Portail en double pile et confinement | 105 min | 300 |
| EX05 | Mise en service, 32 objectifs en dix domaines | 180 min | 300 |
| EX06 | Évolution sans perte, 30 objectifs en dix domaines | 180 min | 300 |
| EX07 | Rétablissement, 30 objectifs en dix domaines | 180 min | 300 |
| EX08 | Reprise et recette, 33 objectifs en dix domaines | 180 min | 300 |

Les quatre simulations complètes couvrent les 62 objectifs. D07.05 distingue l’installation depuis les fichiers signés, la mise à jour par dépôt local et la séance CDN connectée. Le CDN reste non évalué sans une séance autorisée distincte.

## Corrections et contrôles

| Résiduel | Traitement |
| --- | --- |
| A01 | P22 transmet les quatre valeurs aux deux appels. T-P22-ENTRY exécute validate.sh complet avec un double du client et inverse une valeur pour constater l’échec. |
| A02 | Contrat commun pour les rôles, profils, adresses, snapshots et preuves. L’observation des médias d’exam01 applique son propre inventaire. Les tests refusent les mélanges de profils et d’identités. |
| A03 | P25 remonte les assertions enfants et leur statut typé. La notation distingue les pertes observées des éléments encore non évalués. |
| A04 | Trois états initiaux P25 sélectionnés par scénario. Le contrôle observe les écarts bornés et demande un relevé de pair. Seul l’arrêt guidé peut être injecté automatiquement. |
| A05 | P23 filtre la fenêtre, le boot et le chemin/inode liés à l’événement. EX04, EX06 et EX08 prévoient un relevé manuel distinct pour le passage permissif et le retour à enforcing. P24 et le moteur contrôlent le caractère persistant du booléen et documentent la recette différentielle. |
| A06 | Vérification des correspondances bilingues, ports de rôle, périmètres, dépendances et états initiaux distincts. Les conditions de reprise et les preuves intermédiaires sont propres aux scénarios. |
| A07 | Wrappers installés sous la copie revue. Fichiers privés lus en JSON, scripts de candidat exécutés en compte ordinaire et preuves externes conservées par l’évaluateur. |

Le correcteur génère trois formats. Les suites vérifient le partiel, le refus d’un autre boot/examen/VDI, le montage temporaire, la taille LVM, le service incomplet, les signatures déclarées, le cas IPv6, la mauvaise clé, les permissions excessives, le contexte SELinux temporaire, le booléen non persistant et le script invariable. Les observations manuelles restent nécessaires pour les gestes en cours d’exercice, la recette indépendante et la provenance CDN. [Protocole](../mock-exams/protocol.md) · [Tests d’intégration](../tests/integration/lot07.bats)

## Laboratoire inspecté en lecture seule

VirtualBox 7.2.0r170228. Les quatre VM étaient arrêtées. Toutes sont en EFI et disposent de 2 Gio avec lecteur SATA 3 vide. Server01, server02 et infra01 étaient associés à rhcsa-lab. Exam01 était associé à rhcsa-exam. Aucun DVD RHEL 10 n’a été trouvé parmi les supports enregistrés ni dans les emplacements vérifiés. L’hôte indiquait 15,73 Gio de RAM, 2,36 Gio disponibles et 114,34 Gio disponibles sur le volume du dépôt.

Aucun invité démarré, aucune mutation de bloc et aucun résultat RHEL 10 pendant ce lot. Installer et qualifier un invité à la fois avec la mémoire prise en charge par l’installateur. Passer aux recettes de pair lorsque la mémoire permet de réunir les trois rôles. Qualifier à part le réseau d’examen et les deux VDI SATA de 8 Gio d’exam01. Attester les essais nominaux, négatifs, après reboot et après restauration. Les chronos, le comportement SELinux réel et le CDN restent NOT_TESTED.

## Résultats de vérification

- Python et registre. 22 tests unitaires locaux. Audit des 62 objectifs, 26 projets, huit sujets et liens Markdown.
- YAML. 44 fichiers analysés.
- Linux générique. 56 tests Bats de sûreté et d’intégration, dont sept pour ce lot. Les fixtures et les doubles de tests isolent les observations. La régression P22 passe par le point d’entrée complet.
- ShellCheck et shfmt. 155 scripts shell examinés.
