# Architecture du laboratoire

Le poste Windows 11 héberge quatre VM RHEL 10 dans VirtualBox. WSL Ubuntu peut servir à éditer le dépôt et à lancer les contrôles de code. Les projets qui touchent aux disques, au réseau, à la sécurité ou au démarrage s’exécutent depuis les VM identifiées. Une distribution compatible peut aider à répéter des gestes, avec un résultat consigné sous son propre nom.

## Machines et capacité

| VM | Rôle | vCPU | RAM | Disques virtuels |
| --- | --- | ---: | ---: | --- |
| `infra01.lab.test` | DNS de lab, NTP, NFS, HTTP, dépôts RPM et Flatpak | 2 | 2 Gio | OS 30 Gio |
| `server01.lab.test` | Cible d’administration, stockage, boot et récupération | 2 | 2 Gio | OS 30 Gio, 2 × 8 Gio réservés aux exercices |
| `server02.lab.test` | Client ou serveur pair, sondes réseau et transferts | 2 | 2 Gio | OS 30 Gio |
| `exam01.lab.test` | Cible des examens blancs et des preuves de persistance | 2 | 2 Gio | OS 30 Gio, 2 × 8 Gio réservés aux examens |

Le total provisionné est de 152 Gio. Les disques dynamiques et les snapshots consomment de l’espace à mesure des écritures. Prévoir de l’espace supplémentaire pour l’ISO, les contenus Flatpak et les clones. Si le catalogue de contenus dépasse le budget d’`infra01`, augmenter son stockage avant le snapshot de référence. Une séance mobilise généralement deux ou trois VM. Utiliser une installation minimale depuis l’ISO montée localement, vérifier l’architecture x86-64-v3 visible dans l’invité et relever la version mineure de RHEL, le noyau, VirtualBox et le firmware sélectionné. [Architecture RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/10.0_release_notes/architectures) · [Prérequis de l’installateur](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/interactively_installing_rhel_from_installation_media/system-requirements-and-supported-architectures)

## Réseau

```mermaid
flowchart LR
    subgraph LAB["Réseau interne rhcsa-lab"]
        S1["server01"]
        L["Commutateur VirtualBox"]
        S1 --- L
    end
    subgraph EXAM["Réseau interne rhcsa-exam"]
        E["exam01"]
        X["Commutateur VirtualBox"]
        E --- X
    end
    I["infra01"]
    P["server02"]
    I ---|profil formation| L
    P ---|profil formation| L
    I -. profil examen .-> X
    P -. profil examen .-> X
```

Le diagramme montre les deux rattachements possibles des VM de soutien. Sélectionner un seul profil à la fois pour `infra01` et `server02`. Le réseau VirtualBox interne permet aux VM d’un même segment de dialoguer. Les adresses de l’exemple sont modifiables dans l’inventaire et les profils réseau. N’utiliser ni pont, ni redirection de ports, ni réseau host-only pour les exercices de référence. [Modes réseau VirtualBox](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/networkingdetails.html)

| Rôle | IPv4 formation | IPv6 formation | IPv4 examen | IPv6 examen |
| --- | --- | --- | --- | --- |
| `infra01` | 10.200.10.10 | fd52:4853:4100:10::10 | 10.200.20.10 | fd52:4853:4100:20::10 |
| `server01` | 10.200.10.11 | fd52:4853:4100:10::11 | — | — |
| `server02` | 10.200.10.12 | fd52:4853:4100:10::12 | 10.200.20.12 | fd52:4853:4100:20::12 |
| `exam01` | — | — | 10.200.20.21 | fd52:4853:4100:20::21 |

Chaque profil utilise un préfixe IPv4 /24 et IPv6 /64, sans route par défaut et avec DNS interne A et AAAA pour `lab.test`. Les exercices de routage de P21 peuvent ajouter un second segment privé sous un profil éphémère, avec des routes spécifiques et sans accès extérieur. Les exercices de filtrage utilisent deux sources contrôlées ou un profil qui change la provenance de façon vérifiable. Les adresses réservées aux tests, MAC et noms des profils doivent être reportés dans l’inventaire réel.

Pour l’achat ou l’obtention des droits RHEL et la préparation liée au CDN, attacher temporairement une carte NAT à la VM autorisée. Désactiver tout partage de connexion et détacher cette carte avant le snapshot isolé. Vérifier depuis chaque VM l’absence de route par défaut et de résolution DNS hors `lab.test`, ainsi que les réponses positives des services attendus. La souscription individuelle Red Hat Developer permet jusqu’à 16 systèmes selon ses conditions. [FAQ de la souscription individuelle](https://developers.redhat.com/articles/faqs-no-cost-red-hat-enterprise-linux)

## Approvisionnement hors ligne

| Dépendance | Source et prévol |
| --- | --- |
| RHEL et manuels locaux | ISO complète de la version et de l’architecture consignées, avec les paquets de documentation exigés déjà installés. L’image DVD contient BaseOS et AppStream. [Distribution des contenus RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/10.0_release_notes/distribution) |
| DNF et RPM | Servir les contenus autorisés depuis l’ISO et les dépôts de lab. Construire deux versions signées d’un paquet fictif pour les exercices de mise à jour. Inventorier versions, dépendances, provenance, métadonnées et empreintes des clés publiques. |
| Flatpak | Héberger sur `infra01` un dépôt OSTree local avec application de lab et runtime compatible, ou deux remotes locaux. Consigner ID, architecture, branche, commit et clé publique. Valider installation et lancement sans session graphique si l’application est en ligne de commande. Tester depuis un clone vierge, dans les deux portées, sans remote externe. [Référence Flatpak](https://docs.flatpak.org/en/latest/flatpak-command-reference.html) |
| DNS, NTP et NFS | Utiliser la zone locale, Chrony sur `infra01` avec source de lab déclarée pour l’isolement et NFSv4 limité au segment. Tester les exports avec les UID/GID attendus, conserver `root_squash` et vérifier la source NTP réellement sélectionnée par le client. [Synchronisation horaire RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html-single/configuring_time_synchronization/configuring_time_synchronization) |
| Données et sujets | Préparer jeux fictifs, empreintes et sujets séparément. Copier dans la cible uniquement les données, consignes et clients nécessaires. Garder validation de correction et solutions dans le contexte correcteur. |

Tester les dépendances à froid dans un clone de référence à caches vierges et avec carte NAT détachée. Le journal de prévol relève l’accessibilité des remotes internes, la provenance des RPM, l’installation du runtime et de l’application Flatpak, les requêtes NTP et le contenu NFS.

## Disques, console et snapshots

- Créer des disques dédiés à l’hyperviseur. Consigner pour chacun le rôle, l’UUID du média VirtualBox, le contrôleur, le port, la capacité et l’identifiant stable observable depuis l’invité. Qualifier la corrélation sur la VM réelle. Si l’identité stable manque ou se révèle ambiguë, interrompre la procédure avant toute mutation.
- Garder deux disques de 8 Gio sur la cible stockage et la cible d’examen. Vérifier signatures, dépendances, LVM, swap, partitions et montages avant toute opération. Utiliser une empreinte de fichier témoin pour prouver la préservation des données. Distinguer une partition dédiée de tout disque contribuant au démarrage.
- Créer à froid le snapshot `base-rhel10` après installation, `offline-ready` après qualification des services, puis `pre-Pxx` ou `pre-EXxx` avant un exercice sensible. Qualifier sur un clone la restauration des disques d’exercice et examiner les modes de média susceptibles d’exclure des écritures du snapshot.
- Garder la console VirtualBox disponible pour GRUB, récupération, fstab et réseau. Vérifier accès console et restauration avant l’incident. Capturer les preuves avant retour au snapshot et expurger les informations d’abonnement ou d’identité.
- Désactiver le dossier partagé en écriture, glisser-déposer et presse-papiers bidirectionnel pendant les exercices et les examens. Transférer les fichiers nécessaires via les mécanismes de lab. [Configuration des VM VirtualBox](https://docs.oracle.com/en/virtualization/virtualbox/7.1/user/BasicConcepts.html?pubDate=20250618)

L’[inventaire d’exemple](../infrastructure/inventories/lab.example.yaml) déclare les rôles et paramètres à relever. Les VM VirtualBox créées pour cette architecture portent le préfixe `EX200-` pour préserver les noms d’autres laboratoires. Le [guidé P00](../projects/P00-lab-environment/03-guided-lab.md) décrit leur installation et la [procédure de validation](vm-validation.md) définit les preuves à conserver.
