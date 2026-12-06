# Méthodes du corrigé

Confirmer d’abord les prérequis, le couple résultat et persistance, puis choisir un chemin réversible. Lire la fiche de la tâche pour les identifiants exacts. Ces méthodes s’appliquent après remise du sujet ou en apprentissage.

| Famille | Mise en œuvre et alternative | Mesure et pièges |
| --- | --- | --- |
| Fichiers et archives | Utiliser `install -m MODE` pour livrer mode et octets, ou construire puis appliquer `chmod`. `tar -czf ARCHIVE -C RACINE NOM…` produit gzip et `-j` sélectionne bzip2. `ln SOURCE DEST` partage l’inode, `ln -s CHEMIN DEST` crée un chemin indirect. | `cmp` compare les octets, `stat -c '%a %d %i'` le mode, le périphérique et l’inode. Relire l’archive avec `tar -tf`, puis les contenus par `tar -xOf`. |
| Identités et accès | `useradd -u UID -m -s /bin/bash NOM` crée une identité locale. `usermod -aG GROUPE NOM` conserve les groupes existants, `chage -m 1 -M 60 -W 7 NOM` règle trois échéances. Valider un fichier `/etc/sudoers.d/` par `visudo -c`. | Ouvrir une nouvelle session avant `id` et mesurer les refus aussi. Vérifier `sudo -l -U NOM`, les permissions des parents et le masque. |
| RPM, DNF et Flatpak | `rpm -K FICHIER` contrôle la signature du fichier. `dnf install ./PAQUET.rpm ./DEPENDANCE.rpm` lance les dépendances, `dnf upgrade NOM` utilise le dépôt signé indiqué. En mode système, `flatpak remote-add --system --gpg-import=FICHIER NOM URL` ajoute un remote. | Recouper `dnf history info`, le nom de dépôt, la version et l’empreinte. Comparer la portée de `flatpak info --system --show-origin APP` et lancer l’application en compte ordinaire. Ne pas désactiver les vérifications de signature. |
| Bash et planification | Utiliser `[[ ... ]]` avant l’arithmétique et préserver les espaces via `"$@"`. Une boucle `read -r` peut traiter le dernier fragment sans saut final si elle en teste le contenu. Pour cron et at, travailler sous l’identité désignée. Un timer calendaire systemd relie deux unités de même nom. | Tester une borne, une valeur invalide et des valeurs différentes d’un exemple. Comparer `atq`, le journal et `systemctl list-timers`. Le résultat doit venir du lanceur attendu. |
| Services, journaux et boot | `systemctl daemon-reload` recharge la définition. `systemctl enable --now UNITE` cumule activation future et démarrage. Contrôler `journalctl -b` ou `-b -1` selon le boot, et `-u` pour une unité. Utiliser la console avant une action sur GRUB. | Comparer journal, réponse fonctionnelle, activation et boot. Vérifier les deux états avant redémarrage et ne pas redémarrer les services manuellement pendant la recette de persistance. |
| Stockage | Partir des deux chemins by-id qualifiés et préserver le témoin. Après une extension LVM, `resize2fs` agrandit ext4. `lvextend -r` orchestre les deux opérations quand le système de fichiers et le volume le permettent. Pour un point ext4, une entrée fstab `UUID=… … ext4 nodev,nosuid 0 2` lie la configuration à son FS. | `lsblk -o NAME,TYPE,SIZE,UUID,PARTUUID` montre les couches, `lvs -o lv_name,lv_size,devices` les segments, `findmnt -T POINT` la source active. Comparer digest, capacité du FS, options et UUID après reboot. |
| NFS et autofs | Déclarer la source et les options NFSv4.2 approuvées, associer la clé au répertoire parent dans la carte autofs. | Vérifier le point exact, les options effectives et le témoin de lecture réel. Observer le lookup du sous-chemin avant toute sonde qui déclenche l’automontage. |
| Réseau, SSH et firewalld | Vérifier UUID du profil et liaison à la carte avec `nmcli`, adresses et routes des deux familles avec `ip`. Vérifier l’empreinte SSH indépendamment. Associer la zone au profil et inscrire la règle attendue en runtime et permanent. | Comparer `getent` à `dig` direct, maintenir l’IPv6 isolée et mesurer SSH de deux sources. Inspecter `firewall-cmd --list-all` dans les deux états. |
| SELinux | Examiner `getenforce`, `ps -eZ`, `ls -Z` et `matchpathcon -V`. Pour un chemin durable, corriger la règle locale puis la réappliquer. Examiner les affectations locales de port et les booléens actuels et persistants via `semanage`. | Relier la requête, le boot, l’inode et la fenêtre à l’AVC. Mesurer le service et le refus témoin en enforcing avant et après reboot. Un contexte fixé temporairement peut diverger de la politique du chemin. |

## Programmes Bash complets

Créer les fichiers sous l’identité ordinaire, puis adapter le nom au sujet. `[[ ... ]]` compare sans expansion de chemins. `10#` force le décimal pour une valeur qui commence par zéro. `printf` donne un résultat reproductible. Écrire sur stdout seulement après validation de toute entrée.

### D03.01 · Comparer mesure et seuil

~~~bash
#!/usr/bin/env bash
# Vérifier l’arité avant de lire des paramètres susceptibles de manquer.
[[ $# == 2 && $1 =~ ^[0-9]+$ && $2 =~ ^[0-9]+$ ]] || exit 64
# Distinguer une borne incluse d’une mesure insuffisante.
if ((10#$1 >= 10#$2)); then
    printf 'OK\n'
else
    printf 'LOW\n'
fi
~~~

`08 009` donne LOW et `0 0` donne OK. Une chaîne vide, des arguments supplémentaires et les valeurs négatives donnent 64. Sur des données de production de taille arbitraire, choisir un calcul décimal qui gère les limites de Bash. Les valeurs d’exercice restent dans la capacité entière de l’interpréteur.

### D03.02 · Lire une liste d’entiers

~~~bash
#!/usr/bin/env bash
[[ $# == 1 && -f $1 && -r $1 ]] || exit 64
sum=0
# IFS vide préserve les espaces pour les refuser. -r préserve les antislashs.
# La seconde condition conserve le dernier fragment sans saut final.
while IFS= read -r line || [[ -n $line ]]; do
    [[ $line =~ ^[0-9]+$ ]] || exit 64
    sum=$((sum + 10#$line))
done <"$1" || exit 64
# Différer l’affichage jusqu’à la validation de toutes les lignes.
printf '%s\n' "$sum"
~~~

### D03.03 · Préserver les arguments

~~~bash
#!/usr/bin/env bash
(($#)) || exit 64
number=0
# Une itération par argument, y compris les chaînes vides et tabulations.
for argument in "$@"; do
    number=$((number + 1))
    printf '%d:%s\n' "$number" "$argument"
done
~~~

### D03.04 · Consommer la sortie d’une commande système

~~~bash
#!/usr/bin/env bash
[[ $# == 1 && -f $1 && -r $1 ]] || exit 64
# La redirection évite le nom de fichier dans le résultat de wc.
count=$(wc -l <"$1") || exit 64
# L’arithmétique imprimée écarte les espaces de présentation.
printf '%d\n' "$count"
~~~

Un dernier fragment sans saut final compte pour zéro LF. Un fichier vide donne 0. Utiliser une nouvelle graine et un chemin contenant des espaces pour distinguer code fonctionnel et valeur recopiée.

## Préparer une unité et un calendrier

Pour le service d’état, définir `port` et le document exact du sujet. Créer le seul dossier de données et donner à un compte de service dédié des droits de lecture. En lab isolé, un service d’exercice peut servir son dossier avec le module HTTP Python. En production, choisir un service adapté et séparer les droits sur les données. Remplacer PORT et DOCROOT par les valeurs fixes du sujet dans le fichier d’unité, sans variable de shell dans ExecStart.

~~~ini
[Unit]
Description=Témoin HTTP de la séance
Wants=network-online.target
After=network-online.target

[Service]
Type=simple
User=exam-candidate
ExecStart=/usr/bin/python3 -m http.server PORT --bind 10.200.20.21 --directory DOCROOT
NoNewPrivileges=yes
ProtectSystem=strict
ProtectHome=yes

[Install]
WantedBy=multi-user.target
~~~

Pour un témoin oneshot, remplacer le type et ExecStart par un programme fini sous l’identité du sujet. Le programme écrit la valeur attendue dans le seul répertoire approuvé, par exemple avec `printf '%s\n' 'EX08 ready' > /var/lib/ex200-work/EX08/ready.txt`. Donner à ce compte la permission de créer ce seul témoin. Une unité terminée avec succès peut être inactive. Observer `systemctl show -p Result -p ExecMainStatus -p ExecMainStartTimestampMonotonic UNITE` et l’horodatage du fichier après reboot.

Pour un timer de rapport, créer le service homonyme en Type=oneshot avec un `ExecStart=/usr/bin/logger -t ex200-report -- TEXTE` adapté. La section [Timer] remplace les variables de cet exemple par les valeurs réelles. L’unité attendue doit porter le même nom sans suffixe .timer.

~~~ini
[Unit]
Description=Rapport périodique du lab

[Timer]
OnCalendar=*-*-* *:*:SS UTC
AccuracySec=1s
Persistent=true

[Install]
WantedBy=timers.target
~~~

Valider la date avec `systemd-analyze calendar`, puis charger la définition. Pour cron et at, travailler sous exam-candidate. Installer une ligne cron utilisateur sans champ compte, par exemple `* * * * * /usr/bin/printf 'EX05 cron\\n' > /var/lib/ex200-work/EX05/cron.txt`. Pour at, utiliser `at now + 1 minute`, saisir la commande et terminer avec Ctrl-D. Relever `atq` avant échéance, puis contrôler le journal et le contenu lorsque la tâche disparaît. Pour cron, rapprocher deux invocations du lanceur du témoin.

## Séquence stockage après qualification

Partir du plan exact du sujet et des chemins persistants `A`, `B`, `keep`, `exchange`, `data`, `pv1`, `pv2` et `swap_part`. Les valeurs sont fournies par le prévol du rôle et les chemins des partitions par `lsblk` et les liens by-id. Garder la première preuve du témoin externe, le snapshot et la console. L’écriture de la table ou le formatage détruit des données sur la cible choisie. Demander une autorisation séparée avant une telle commande. Garder A1 intact s’il contient le témoin. Les commandes ci-dessous sont réservées aux objets assignés et approuvés.

~~~bash
# Lire sans installer de nouvelle signature et vérifier tout parent.
sudo lsblk -o NAME,TYPE,SIZE,FSTYPE,PARTUUID,UUID,MOUNTPOINTS -- "$A" "$B"
sudo parted "$A" unit MiB print free
sudo parted "$B" unit MiB print free
# En console fdisk, choisir la partition et le type du plan, puis contrôler avant w.
sudo fdisk "$A"
sudo fdisk "$B"
# À faire seulement sur les partitions neuves dont le format reste à livrer.
sudo mkfs.vfat "$exchange"
sudo mkfs.xfs "$data"
# Le support ext4 préexistant est conservé. Ne jamais le reformater pour monter.
sudo blkid "$keep" "$exchange" "$data"
~~~

Préserver les autres déclarations fstab. Une ligne ext4 de lab s’écrit `UUID=UUID_FS POINT ext4 rw,nodev,nosuid 0 2`. Une ligne swap s’écrit `UUID=UUID_SWAP none swap defaults 0 0`. Créer les points de montage avant application. Pour les formats demandés, utiliser le type correspondant et la source approuvée. Contrôler `findmnt --verify`, recharger les unités générées puis monter chaque point du sujet. Mesurer avec `findmnt --mountpoint POINT`, faire les opérations de lecture/écriture requises et démonter seulement les points concernés en l’absence de processus qui les utilisent.

~~~bash
# Confirmer B1 et B2 avant d’écrire les signatures LVM.
sudo pvcreate "$pv1"
sudo pvcreate "$pv2"
# Pour un VG neuf uniquement. Sur un VG existant, préserver son UUID.
sudo vgcreate "$vg" "$pv1"
sudo vgextend "$vg" "$pv2"
# Quand le sujet exige un LV neuf, choisir la capacité initiale avant extension.
sudo lvcreate -L 512M -n work "$vg"
lv="/dev/$vg/work"
# mkfs.ext4 s’applique seulement au LV neuf destiné à porter le témoin.
sudo mkfs.ext4 "$lv"
# Monter selon le contrat, introduire le témoin initial et capturer son empreinte.
sha256sum "$point_lv/witness.txt"
# lvextend augmente la couche bloc. resize2fs augmente le FS ext4.
sudo lvextend -L "${final_mib}M" "$lv"
sudo resize2fs "$lv"
sudo dumpe2fs -h "$lv" | grep -E '^Block (count|size):'
sudo lvs -o lv_name,lv_uuid,lv_size,devices "$vg"
sha256sum "$point_lv/witness.txt"
# Pour A4 exclusivement et après confirmation de la signature autorisée.
sudo mkswap "$swap_part"
sudo swapon "$swap_part"
swapon --show=NAME,TYPE,SIZE
~~~

Un VG qui possède déjà B1 peut recevoir B2 seulement si le scénario le demande. Une partition ou un LV temporaire est créé puis retiré dans la séance réservée. Identifier la seule partition vide approuvée dans fdisk avant d’utiliser d. Pour un PV qui n’appartient à aucun VG, `pvremove CHEMIN` retire son identité. `lvremove /dev/VG/TEMOIN` retire seulement le volume temporaire vide confirmé. Comparer les UUID après redémarrage. Vérifier `lvmdevices` si le périphérique physique attendu n’apparaît pas. Garder les références initiales et éviter de masquer un défaut en désactivant le filtre global.

## SSH et Apache

Pour SSH, résoudre l’empreinte sur la console. Ajouter seulement la clé publique approuvée dans `~/.ssh/authorized_keys` du compte demandé, propriétaire de son dossier `.ssh` en 0700 et du fichier en 0600. Depuis server02, vérifier indépendamment les deux clés avec `ssh -4 -o IdentitiesOnly=yes -i CLE` et `ssh -6 -o IdentitiesOnly=yes -i CLE`. Ne pas accepter automatiquement une clé inconnue. Pour le filtrage, associer la zone au profil de la carte. Vérifier IPv4 10.200.20.12/32 et IPv6 fd52:4853:4100:20::12/128 depuis le pair approuvé. Retirer l’ouverture SSH générale de la seule zone du scénario lorsqu’elle est contraire au sujet. La recette de pair vérifie aussi le refus d’infra01.

Pour un Apache confiné, déposer un fragment sous `/etc/httpd/conf.d/` après confirmation du port. Remplacer PORT, ROOT et BACKEND par les valeurs du sujet. `ProxyRequests Off` retire la fonction de proxy direct. Appliquer et tester la politique SELinux et la zone du profil isolé séparément.

~~~apache
Listen PORT
<VirtualHost *:PORT>
    DocumentRoot ROOT
    <Directory ROOT>
        Require all granted
    </Directory>
    ProxyRequests Off
    ProxyPass /relay/ BACKEND/
    ProxyPassReverse /relay/ BACKEND/
</VirtualHost>
~~~

Si la politique de chemin est demandée, configurer uniquement ROOT avec `semanage fcontext`. Garder distinct le témoin holdback conçu pour rester refusé. `restorecon` applique les règles au fichier réel. `httpd -t`, `systemctl`, la sortie de `ss -ltnp` et la requête depuis le pair permettent de séparer syntaxe, démarrage, socket et règle d’accès. Conserver SELinux enforcing pour la recette positive, la vérification du relais et le contrôle négatif.
