# Préparer les trois chemins de distribution

## P07-G01

Dans le lab, relever le point de montage du DVD vérifié. Au besoin, monter en lecture seule le lecteur explicitement identifié depuis la console. L’exemple [dvd.repo.example](configs/dvd.repo.example) sépare BaseOS et AppStream. Le DVD reste désactivé par défaut dans la configuration. Contrôler sa lisibilité pendant une invocation dédiée. Garder la clé publique Red Hat séparée de celle du lab.

```bash
# Contrôler le média monté et interroger ses deux arbres dans cette invocation.
findmnt --mountpoint /mnt/rhel10 --output SOURCE,FSTYPE,OPTIONS
sudo dnf --disablerepo='*' --enablerepo=ex200-dvd-baseos,ex200-dvd-appstream --refresh makecache
```

Sous `server01`, préparer le dépôt file:// du bundle signé sous `/srv/ex200-repo/rpm/` via la [procédure d’infrastructure](../../infrastructure/repositories/README.md). Comparer la clé à l’empreinte approuvée. Publier `ex200-rpm.repo` en root et mode 0644 en adaptant les entrées de [la fixture guidée](fixtures/guided.repo).

```bash
# Sur server01, copier la clé dont le bundle et l'empreinte ont été contrôlés.
sudo install -o root -g root -m 0644 "$bundle/public.asc" /etc/pki/rpm-gpg/RPM-GPG-KEY-ex200
# Les apostrophes protègent le glob du shell ; seul le dépôt de base est activé pour ce processus.
sudo dnf --disablerepo='*' --enablerepo=ex200-base --refresh repolist
# --qf demande des champs explicites. Le dernier argument est le nom du paquet.
sudo dnf --disablerepo='*' --enablerepo=ex200-base repoquery \
    --qf '%{name}|%{version}|%{release}|%{arch}' ex200-alpha-agent
# Seule la base contient la version 1.0 de ce jeu.
sudo dnf --disablerepo='*' --enablerepo=ex200-base install ex200-alpha-agent
dnf history list
```

Confirmer la source et l’EVR installée. Vérifier le candidat de mise à jour avant tout changement, puis effectuer la mise à jour en n’autorisant que le dépôt de mises à jour. Pour D07.05, consigner aussi la transaction depuis un fichier signé de P06. [Référence](02-command-reference.md)

## Atelier CDN connecté · P07-M02

Utiliser une VM RHEL 10 qualifiée et un snapshot dédié avec l’accord de l’encadrant. Autoriser temporairement une carte NAT. Vérifier l’horloge et la résolution DNS. Si l’invité n’est pas enregistré, lancer `sudo subscription-manager register` en session interactive avec la souscription autorisée. Garder les saisies, la preuve d’identité RHSM et les certificats dans la séance privée. Si aucun accès valide n’est disponible, consigner `NOT_TESTED P07-M02`. [Enregistrement Red Hat](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/pdf/interactively_installing_rhel_from_installation_media/Red_Hat_Enterprise_Linux-10-Interactively_installing_RHEL_from_installation_media-en-US.pdf)

```bash
# Lire les IDs réellement autorisés. Fixer ensuite baseos et appstream à ces IDs.
sudo subscription-manager repos --list-enabled
sudo dnf --disablerepo='*' --enablerepo="$baseos,$appstream" --refresh makecache
# Remplacer paquet par le nom d'un paquet convenu avec l'encadrant.
sudo dnf --disablerepo='*' --enablerepo="$baseos,$appstream" repoquery "$paquet"
rpm -q "$paquet"
# Lire le plan avant de confirmer. Laisser actifs les greffons RHSM.
sudo dnf --disablerepo='*' --enablerepo="$baseos,$appstream" install "$paquet"
sudo dnf --disablerepo='*' --enablerepo="$baseos,$appstream" upgrade "$paquet"
rpm -q "$paquet"
sudo dnf history list
```

Si un dépôt accessible est désactivé, `sudo subscription-manager repos --enable="$id"` l’active pour la séance. Si `upgrade` ne propose aucun candidat plus récent, consigner l’absence de mise à jour et conserver cette partie à vérifier depuis une version initiale plus ancienne et autorisée. Identifier les transactions par leur ID et contrôler la provenance avec `dnf history info ID`. En cas d’échec, vérifier d’abord l’horloge, DNS, TLS et l’accès RHSM depuis la VM. Si la séance a créé un enregistrement RHSM temporaire, le retirer avec `sudo subscription-manager unregister` avant la restauration. Retirer NAT, restaurer le snapshot et contrôler l’isolement. [Gestion DNF sous RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/managing_software_with_the_dnf_tool/index)
