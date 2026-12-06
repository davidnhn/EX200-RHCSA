# EX03 — Espace de production Mercure

Mercure ajoute des capacités au serveur qui héberge ses relevés. Conserver les données de départ et rendre visibles les nouvelles capacités et l’export.

**90 minutes · 300 points.** Exécuter manuellement sur la cible attribuée. [Topologie du candidat](topology.md)

Entrées /srv/ex200-exam-input/EX03, travaux /var/lib/ex200-work/EX03. Utiliser la documentation locale. Remettre le sujet avant le redémarrage de contrôle, sauf gestes de démarrage demandés pendant l’épreuve. Les observations intermédiaires sont relevées avec l’évaluateur. Les accès explicites depuis les pairs sont réalisés dans les VM assignées. Les résultats persistants doivent être observables sans réparation après reboot.

## Plan de stockage approuvé

Mettre les deux VDI dédiés en conformité avec le plan entier. Les VDI A et B de 8 Gio sont reconnus dans l’inventaire par rôle, média, port et by-id. Attendre la confirmation avant toute mutation. La partition temporaire du volet PV, si demandée, est B3 de 512 Mio dans la séance séparée.

| Partition | Mio / MiB | Rôle / Role |
| --- | ---: | --- |
| A1 | 704 | keep |
| A2 | 288 | exchange |
| A3 | 896 | data |
| A4 | 352 | swap |
| B1 | 4096 | pv1 |
| B2 | 1024 | pv2 |

Type GPT Microsoft Basic pour exchange, Linux FS pour keep et data, swap pour swap et Linux LVM pour pv1 et pv2. Les points sont /mnt/ex200-ex03-keep, /mnt/ex200-ex03-exchange, /mnt/ex200-ex03-data et /mnt/ex200-ex03-lv. Un volume work qui doit croître part de 512 Mio et reçoit avant tout changement le témoin volume-witness.txt sous le nom witness.txt. Le témoin préservé d’A1 s’appelle witness.txt.

## EX03-T05 — Stockage local

### EX03-C01 — Partitionner GPT (18 pts)

Sur les deux VDI qualifiés seulement, livrer les partitions GPT numérotées du plan de stockage. Vérifier type et alignement au Mio.

### EX03-C02 — Retirer la partition temporaire (18 pts)

Retirer une entrée temporaire vide de la séance et garder la preuve de son absence.

### EX03-C03 — Gérer les PV (18 pts)

Les partitions B1 et B2 désignées sont deux PV avec identités distinctes.

### EX03-C04 — Créer et retirer un PV temporaire (18 pts)

Lors d’un essai séparé du snapshot, créer et retirer le PV temporaire B3 vide hors VG, puis démontrer l’absence de signature du PV retiré.

### EX03-C05 — Composer le groupe (18 pts)

Le groupe ex200-ex03 contient exactement B1 et B2, tous deux inventoriés. Vérifier le groupe après reboot.

### EX03-C06 — Tracer l’ajout de B2 (18 pts)

Relever l’identité de B1 et B2 avant et après l’ajout de B2, ainsi que l’identité stable du groupe.

### EX03-C07 — Gérer les LV (18 pts)

Dans ex200-ex03, livrer le LV linéaire work de 1408 Mio.

### EX03-C08 — Créer et retirer un LV temporaire (18 pts)

Démontrer la création et la suppression d’un LV temporaire vide du même groupe sans toucher aux volumes utilisés.

### EX03-C09 — Montage durable (18 pts)

Monter le FS ext4 d’A1 par son UUID de FS sur /mnt/ex200-ex03-keep avec nodev,nosuid. Préserver les autres entrées fstab et établir ce montage sans intervention après reboot.

### EX03-C10 — Ajout non destructif et swap (18 pts)

Ajouter la swap sur A4 et la retrouver active après redémarrage. Vérifier le témoin de A1 sous /mnt/ex200-ex03-keep. L’état de référence du témoin doit rester inchangé au fil des ajouts.

## EX03-T06 — Systèmes de fichiers

### EX03-C11 — Monter trois formats (18 pts)

Livrer A2 VFAT, A1 ext4 et A3 XFS. Utiliser les points /mnt/ex200-ex03-exchange, /mnt/ex200-ex03-keep et /mnt/ex200-ex03-data avec rw,nodev,nosuid.

### EX03-C12 — Tester le cycle de montage (17 pts)

Observer une lecture, une écriture et un démontage contrôlé, puis remettre les montages de recette.

### EX03-C13 — Accéder à un export NFS (17 pts)

Monter 10.200.20.10:/srv/ex200-nfs/ex03 sur /mnt/ex200-ex03-nfs en NFSv4.2, hard,nodev,nosuid. Lire le témoin « EX03 export ». Observer le démontage, puis restaurer la vue pour la correction.

### EX03-C14 — Automonter l’export (17 pts)

Rendre l’export 10.200.20.10:/srv/ex200-nfs/ex03 disponible par une carte indirecte sous /mnt/ex200-ex03-auto/share, en NFSv4.2, hard,nodev,nosuid. Observer le déclenchement et l’expiration, puis un nouvel accès au témoin. Rejouer après reboot. Configurer le délai d’expiration de la carte à 30 secondes.

### EX03-C15 — Agrandir le LV et ext4 (17 pts)

Agrandir le LV work de ex200-ex03 à 1408 Mio et le FS ext4 jusqu’à sa capacité disponible. Conserver le témoin initial à /mnt/ex200-ex03-lv/witness.txt, monter avec nodev,nosuid et vérifier intégrité, taille et disponibilité après reboot. Faire relever les identités, la taille et l’empreinte du témoin avant extension.

### EX03-C16 — Rétablir l’accès d’équipe (17 pts)

Sous /var/lib/ex200-work/EX03, obtenir shared comme répertoire de groupe atelier03 (GID 46103) avec mode 2770. Un membre doit pouvoir écrire, un compte étranger doit être refusé.

### EX03-C17 — Confirmer l’accès effectif (17 pts)

Un membre doit pouvoir écrire dans shared et un compte étranger doit être refusé.
