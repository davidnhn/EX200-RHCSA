# Configurer et diagnostiquer

| Besoin | Syntaxe et résultat |
| --- | --- |
| Déclarer un dépôt | `/etc/yum.repos.d/` contient des fichiers INI `.repo`. Le nom entre crochets devient l’identifiant. `baseurl` désigne le parent de `repodata`. `enabled=1` active, `gpgcheck=1` vérifie les RPM, `repo_gpgcheck=1` vérifie la métadonnée signée et `gpgkey` indique la clé publique. |
| Dépôt DVD | `mount -o ro MEDIA /mnt/rhel10` monte le média explicitement identifié. Les entrées `file:///mnt/rhel10/BaseOS` et `.../AppStream` pointent vers des arbres distincts. `findmnt /mnt/rhel10` vérifie le média, son type et son mode. Les fichiers de ce DVD restent dans le lab. |
| Métadonnées | `createrepo_c DOSSIER` indexe les RPM de ce dossier. Le refaire après un changement de paquet et signer le nouveau `repomd.xml`. `--update` réutilise des métadonnées existantes quand les contenus correspondent, avec des vérifications avant publication. |
| Tester une source | `dnf --disablerepo='*' --enablerepo=ID --refresh repolist` neutralise les autres dépôts, choisit ID et force la relecture. Le motif `*` doit rester cité. `dnf makecache` prépare les métadonnées. Préférer un installroot temporaire ou une VM propre pour une preuve de cache vierge. |
| Choisir un candidat | `dnf --disablerepo='*' --enablerepo=ID repoquery --qf '%{name} %{version}' NOM` limite la source et les champs. Confirmer l’option et les étiquettes avec `dnf repoquery --querytags`. L’interrogation ne réalise aucune installation. |
| Tester HTTP ou DNS | `getent ahostsv4 NOM` consulte le résolveur configuré. `curl --fail --silent --show-error --max-time 5 URL` signale une réponse HTTP négative et borne la durée. Tester le chemin exact de `repomd.xml`. Une absence de réponse ne se corrige pas en élargissant la confiance. |
| Transiger | `dnf --disablerepo='*' --enablerepo=ID install NOM` fait résoudre par ID. `dnf upgrade NOM` sélectionne la version disponible supérieure. `dnf install ./PAQUET.rpm` désigne un fichier. Lire `dnf history info ID` pour l’origine effectivement observée. |
| CDN | `subscription-manager identity` et `subscription-manager repos --list-enabled` lisent le contexte RHSM. Suivre la procédure Red Hat pour enregistrer l’invité sans écrire ses secrets dans la ligne de commande ou le rapport. |

Voir `man dnf`, `man dnf.conf`, `man createrepo_c`, `man subscription-manager`. Si le serveur répond 404, vérifier le parent de `repodata`. Si les métadonnées existent mais la clé ne concorde pas, vérifier la publication et son empreinte avant de livrer. [Gestion DNF RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/managing_software_with_the_dnf_tool/index)
