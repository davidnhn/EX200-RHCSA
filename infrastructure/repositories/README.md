# Fabriquer et importer les dépôts du lab

Les sources suivies sont originales et les deux constructeurs travaillent en compte ordinaire. Les sorties et clés générées restent dans un dossier privé ignoré, puis sont copiées vers `infra01` après validation. Utiliser une VM de préparation connectée pour l’outillage et la récupération officielle du DVD. L’acquisition de paquets Red Hat et l’ouverture temporaire d’une carte NAT dépendent de la souscription et de l’autorisation décrites dans [P00](../../docs/qualification-rhel10.md).

| Besoin | RPM | Flatpak |
| --- | --- | --- |
| Préparation connectée | Python 3, RPM `rpm-build`, `rpm-sign`, `createrepo_c`, GnuPG et dépendances correspondantes | Python 3, GCC, binutils, `flatpak`, `ostree`, GnuPG. La fixture nécessite x86_64. |
| Client minimal à contrôler | `dnf`, `rpm`, `rpmkeys`, man et outils usuels | `flatpak`, `ostree`, `bubblewrap` et leurs dépendances RPM. Utiliser un compte apprenant pour les lancements. |
| État de départ | `rpm/base` contient agent et commun 1.0, et un paquet obsolète. `rpm/updates` fournit agent et commun 2.0. | `flatpak/v1` fournit le runtime et trois applications CLI. `flatpak/v2` publie la génération 2 avec le même runtime et les mêmes identifiants. |
| Incidents | `rpm/missing-dependency` contient les agents 2.0 signés sans leur dépendance exacte. | `flatpak/missing-runtime` contient les applications sans runtime. |
| Identité | GPG signé pour chaque RPM, `repomd.xml` détaché, clé publique du bundle | Commits OSTree et summary signés par la clé publique du bundle |

Depuis la racine du dépôt, sous Linux et utilisateur ordinaire, préparer un parent privé de votre choix. Le constructeur exige un nouveau nom par production.

```bash
install -d -m 0700 "$HOME/ex200-builds"
python3 infrastructure/repositories/build-rpm.py "$HOME/ex200-builds/rpm-01"
python3 infrastructure/repositories/build-flatpak.py "$HOME/ex200-builds/flatpak-01"
```

`install -d` crée le répertoire et `-m 0700` limite l’accès. Les destinations contiennent chacune un dossier `bundle`. Les constructeurs impriment l’empreinte publique et utilisent un répertoire GnuPG temporaire, hors du bundle. Garder l’empreinte via un canal de confiance avant le transfert et la fournir séparément sur le client. Pour chaque lot de dépôt à transférer, recopier l’arborescence complète par SCP ou un support local. Un répertoire copié par un procédé qui modifie les octets échouera au contrôle. Vérifier de nouveau après import.

```bash
python3 infrastructure/repositories/bundle.py /chemin/prive/bundle EMPREINTE_PUBLIQUE
```

Le contrôle exige la clé primaire approuvée, une signature valide et une liste exhaustive de contenus. Il refuse les liens et les fichiers imprévus. Exporter le DVD officiel par un canal Red Hat distinct. Les paquets de BaseOS et AppStream, les certificats de souscription, les bundles, signatures de séance et clés privées restent hors du dépôt Git. Une régénération crée une nouvelle clé. Pour une réparation, réutiliser le bundle vérifié précédemment ou réapprouver explicitement le nouveau, sans mélanger leurs chemins.

## Recette hors ligne

1. Retirer NAT et vérifier l’isolation côté VirtualBox et dans les invités. Disposer d’un snapshot propre ou de répertoires isolés. Conserver un relevé de version et d’empreinte de dépôt.
2. Sur `infra01`, contrôler à nouveau le bundle, puis déployer les seules arborescences `rpm/` et `flatpak/` sous `/var/www/html/lab/` pour servir le HTTP interne. Garder le dossier `packages/` comme source locale, le cas échéant dans un emplacement séparé. Pour l’URL file:// de P07, copier `rpm/` vers `/srv/ex200-repo/rpm/`. Ces changements sont réservés aux VM identifiées. Déployer la clé publique vérifiée et maintenir SELinux enforcing. Depuis `server01`, vérifier les réponses à `repodata/repomd.xml` et `summary` par les URL prévues. [Services P00](../../projects/P00-lab-environment/configs/services.md)
3. RPM. Démarrer depuis un snapshot propre et isoler la configuration à deux dépôts avec `--disablerepo='*'`. Vérifier une résolution depuis un cache neuf et effectuer transaction d’installation puis de mise à jour. Pour l’incident de dépendance, utiliser un état sans le paquet commun correspondant, sans cache des autres remotes. Le [contrôle isolé](rpm/rehearse.sh) utilise un installroot éphémère et un DNF sans dépôt externe pour reproduire les deux transactions et le refus attendu.
4. Flatpak. Employer un compte neuf ou un snapshot vierge de l’installation visée. Ajouter uniquement le remote signé de lab et installer sans Internet. Comparer les refs et lancer le binaire CLI. Basculer le même remote vers v2, mettre à jour et désinstaller un témoin. Repartir d’un état sans runtime pour le contre-test. Éviter qu’un runtime présent dans une autre portée satisfasse déjà la dépendance. Pour rétablir l’état initial, restaurer le snapshot et revenir à la version et à la clé consignées.
5. Conserver commandes, versions, codes retour et preuves avant/après redémarrage. Sous une distribution de test, indiquer la version et faire apparaître la différence de plateforme dans le rapport. [Validation RHEL 10](../../docs/vm-validation.md)

Le champ `archive` d’OSTree et ses objets conviennent à la réplication de ces fixtures originales. `flatpak search` dépend d’un index AppStream. Le remote CLI de lab se vérifie avec `remote-ls` et les références complètes. [Documentation DNF RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/managing_software_with_the_dnf_tool/index) · [Référence Flatpak](https://docs.flatpak.org/en/latest/flatpak-command-reference.html)
