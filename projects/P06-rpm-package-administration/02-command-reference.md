# Référence RPM et DNF

Les lectures se font en compte ordinaire si les fichiers sont lisibles. Vérifier sur l’invité `rpm --version`, `dnf --version`, `rpm --help` et `dnf COMMANDE --help`. Les formes sont recoupées avec les manuels RHEL 10. Les transactions requièrent root et un snapshot du scénario.

| Besoin | Commande, options et décision attendue |
| --- | --- |
| Identité installée | `rpm -q NOM` interroge la base. `rpm -qa --queryformat '%{NAME}\t%{VERSION}-%{RELEASE}\t%{ARCH}\n'` énumère tous les paquets et choisit les champs de sortie. La chaîne entre apostrophes est remise à RPM. |
| Métadonnées & inventaire | `rpm -qi NOM` affiche les informations. `-ql` liste les fichiers, `-qc` sélectionne la configuration et `-qd` la documentation. `rpm -qf -- CHEMIN` part d’un objet installé et cherche son paquet propriétaire. `--` termine les options. |
| Artefact hors base | `rpm -qpi PAQUET.rpm` combine interrogation, fichier de paquet et informations. `rpm -qpR PAQUET.rpm` lit les dépendances sans installer. Comparer l’EVR et le fournisseur avant une transaction. |
| Vérifier | `rpm -V NOM` compare la base à l’état effectif, par exemple `S` taille, `M` mode et `5` digest. `rpm -K PAQUET.rpm` vérifie signatures et digests, aussi disponible via `rpmkeys --checksig --verbose`. Exiger une signature validée par la clé approuvée, en plus de digests corrects. |
| Installer un RPM brut | `rpm -ivh PAQUET.rpm` combine install, verbose et indicateur de progression. `rpm -Uvh PAQUET.rpm` met à niveau ou installe. `rpm -e NOM` retire le paquet et modifie base et fichiers. Inspection pédagogique via un snapshot. Préférer DNF pour résoudre les dépendances. |
| Installer ou retirer au niveau EX200 | `dnf install NOM` cherche dans les dépôts activés. `dnf install ./PAQUET.rpm` sélectionne un fichier local et résout les dépendances par les dépôts autorisés. `dnf remove NOM` propose le retrait et peut en proposer d’autres. Relire le plan. |
| Mise à jour et réparation | `dnf upgrade NOM` sélectionne une version plus récente disponible. `dnf reinstall NOM` réinstalle la même version si le dépôt la fournit. Contrôler les sauvegardes et éventuels `.rpmnew`. |
| Origine, fournisseurs et diagnostic | `dnf provides '*/CHEMIN'` recherche le fournisseur, le glob cité est lu par DNF. `dnf repoquery --requires NOM` montre des dépendances de candidats. `dnf history list` puis `dnf history info ID` montrent le plan exécuté, la provenance et le résultat. |

Relire `man rpm`, `man rpmkeys` et `man dnf` sur l’invité. Quand `rpm -q NOM` ne trouve pas un paquet, comparer avec `rpm -qp LOCAL.rpm` puis `dnf repoquery NOM`. Si le composant commun manque, le diagnostic part de `rpm -qpR` puis des candidats disponibles. Corriger la source ou la version nécessaire en maintenant les contrôles de dépendances et d’intégrité. [Commandes DNF](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/managing_software_with_the_dnf_tool/index) · [RPM sur RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/considerations_in_adopting_rhel_10/software-management)
