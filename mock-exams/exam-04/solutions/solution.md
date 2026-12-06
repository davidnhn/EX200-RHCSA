# Corrigé raisonné · EX04

Accès au portail d’atelier. Réserver 10 minutes au plan, 68 à l’exécution et le reste aux preuves et vérifications.
Repérer dès la lecture les gestes manuels et les dépendances. Confirmer les états courants à la remise, puis vérifier les résultats persistants au reboot de contrôle.

[Méthodes, options, vérifications et diagnostics](../../solution-reference.md)

## EX04-C01 · Profil réseau persistant

Comparer la MAC et l’interface au relevé VirtualBox avant d’éditer avec nmcli. Fixer manuellement deux adresses sans passerelle, never-default dans les deux familles et autoconnect. Comparer UUID actif et configuration, puis sonde depuis le pair.

Contrôle · Livrer le profil actif ex200-ex04 sur la seule carte inventoriée. Adresses 10.200.20.21/24 et fd52:4853:4100:20::21/64, configuration manuelle et autoconnect. Aucune passerelle ni route extérieure. Vérifier après reboot. [Projet P21](../../../projects/P21-network-configuration/README.md)

## EX04-C02 · Résolution du nom

Distinguer hostnamectl, accès NSS et réponse du DNS. Tester A et AAAA via le résolveur configuré et explicitement sur infra01. Une ligne /etc/hosts peut masquer un défaut. Conserver l’autorité du profil NetworkManager.

Contrôle · Configurer le nom statique ex04.lab.test. Le DNS d’infra01, le résolveur configuré et NSS doivent renvoyer les adresses de l’examen. Aucune entrée locale ne doit masquer ce nom. Observer après reboot. [Projet P21](../../../projects/P21-network-configuration/README.md)

## EX04-C03 · Activation durable de SSH

Vérifier la définition et ses dépendances, puis la relire dans systemd. start agit maintenant, enable crée la liaison durable. Tester le véritable effet et, après le nouveau boot, sans geste de correction.

Contrôle · Rendre sshd.service actif et activé au boot d’exam01. [Projet P21](../../../projects/P21-network-configuration/README.md)

## EX04-C04 · Disponibilité SSH du pair

Vérifier réseau, rôle et preuve du pair. Faire le test depuis la source prévue et relever la décision et sa raison. Pour SSH, vérifier le pin en console, sélectionner la clé attendue et interdire tout repli. Distinguer identité, refus réseau et refus d’authentification.

Contrôle · Depuis server02, vérifier l’arrivée d’une bannière SSH d’exam01 sur IPv4 et IPv6, y compris au nouveau boot. [Projet P21](../../../projects/P21-network-configuration/README.md)

## EX04-C05 · Filtrage des deux sources

Vérifier réseau, rôle et preuve du pair. Faire le test depuis la source prévue et relever la décision et sa raison. Pour SSH, vérifier le pin en console, sélectionner la clé attendue et interdire tout repli. Distinguer identité, refus réseau et refus d’authentification.

Contrôle · Le port SSH 22 d’exam01 accepte server02 et refuse infra01 en IPv4 et IPv6. Confronter les décisions à la route source, au vrai service et à la règle effective de firewalld. Rejouer après reboot. [Projet P22](../../../projects/P22-ssh-firewall/README.md)

## EX04-C06 · Ouverture Web dédiée

Rattacher la carte interne à la zone prévue. Ajouter seulement le port TCP demandé et appliquer sa version permanente. Contrôler les deux vues, l’écoute réelle et la provenance des autres règles.

Contrôle · Dans la zone ex200-ex04 de la seule carte interne, rendre le port TCP 18204 autorisé en runtime et permanent. Conserver le filtrage SSH du jeu s’il est évalué et préserver les autres zones. [Projet P22](../../../projects/P22-ssh-firewall/README.md)

## EX04-C07 · Masque de création

Configurer umask 027 pour l’identité prévue lors d’une vraie session de connexion. Comparer un fichier et un répertoire nouvellement créés. Les objets préexistants gardent leur mode.

Contrôle · Dans une nouvelle session de connexion exam-candidate, le masque par défaut est 0027. Vérifier l’effet sur un nouveau fichier et un nouveau répertoire sans toucher aux modes existants. [Projet P05](../../../projects/P05-permissions/README.md)

## EX04-C08 · Accès SSH par clé

Vérifier réseau, rôle et preuve du pair. Faire le test depuis la source prévue et relever la décision et sa raison. Pour SSH, vérifier le pin en console, sélectionner la clé attendue et interdire tout repli. Distinguer identité, refus réseau et refus d’authentification.

Contrôle · Depuis server02, atteindre exam-candidate avec la clé d’exercice approuvée et l’empreinte hôte vérifiée en console. Une autre clé doit être refusée sans repli vers le mot de passe, dans les deux familles. [Projet P22](../../../projects/P22-ssh-firewall/README.md)

## EX04-C09 · Enforcing et permissive

Sur l’invité de lab identifié et isolé, vérifier le mode déclaré et le mode réel. Toute observation permissive est brève, en console et avec retour immédiat à enforcing.

Contrôle · Observer le passage contrôlé au mode permissif et le retour immédiat à enforcing sur le snapshot autorisé. Le mode courant et la configuration pour le prochain boot doivent être enforcing. [Projet P23](../../../projects/P23-selinux-fundamentals/README.md)

## EX04-C10 · Identifier les types

Comparer le domaine du processus avec ps -eZ et le type du fichier avec ls -Z. Rechercher la règle de chemin, définir l’exception persistante de ce dossier si nécessaire, puis appliquer restorecon. Rejouer matchpathcon et la vraie requête.

Contrôle · Identifier le domaine httpd_t du véritable Apache et le type httpd_sys_content_t du fichier /srv/ex200-ex04-web/probe.txt. Conserver l’association au processus et au fichier du jeu. [Projet P23](../../../projects/P23-selinux-fundamentals/README.md)

## EX04-C11 · Restaurer le contexte de chemin

Comparer le domaine du processus avec ps -eZ et le type du fichier avec ls -Z. Rechercher la règle de chemin, définir l’exception persistante de ce dossier si nécessaire, puis appliquer restorecon. Rejouer matchpathcon et la vraie requête.

Contrôle · Rétablir le contexte httpd_sys_content_t attendu de /srv/ex200-ex04-web/probe.txt. La politique effective de chemin et le type réel doivent coïncider aussi après reboot. [Projet P23](../../../projects/P23-selinux-fundamentals/README.md)

## EX04-C12 · Port Apache confiné

Choisir le port libre prévu, observer le refus de liaison puis étiqueter localement le port TCP avec http_port_t. Vérifier la syntaxe Apache, la réponse depuis le pair et le maintien de la politique enforcing.

Contrôle · Publier /probe.txt sur le port TCP 18204 d’exam01 avec le vrai Apache en enforcing. Associer localement ce port à http_port_t. La réponse attendue est « EX04 web » suivie d’un saut de ligne et doit survivre au reboot. [Projet P24](../../../projects/P24-selinux-web-server/README.md)

## EX04-C13 · Relais inverse restreint

Confronter le backend direct et le relais. Après le refus name_connect attribué au vrai processus et à l’instant, tester httpd_can_network_relay puis sa persistance. Contrôler la portée, la réponse et le maintien de l’autre refus.

Contrôle · Le chemin /relay/probe.txt du port 18204 doit relayer exclusivement le témoin « EX04 backend » d’infra01. Rendre persistant le booléen de relais ciblé. Garder la permission générale de connexion à off et /holdback.txt inaccessible (HTTP 403). [Projet P24](../../../projects/P24-selinux-web-server/README.md)

## EX04-C14 · Observer le mode permissif transitoire

Identifier le snapshot et garder la console. Lire getenforce, puis effectuer le passage temporaire sous le regard de l’évaluateur. Utiliser setenforce 0 pour le mode courant permissif et setenforce 1 pour reprendre enforcing. Le fichier /etc/selinux/config fixe le défaut du prochain boot. Observer le résultat du service seulement après le retour à enforcing. [Recette P23](../../../projects/P23-selinux-fundamentals/03-guided-lab.md)

## Grille de révision

| Critère | Objectif | Projet |
| --- | --- | --- |
| EX04-C01 | D08.01 | P21 |
| EX04-C02 | D08.02 | P21 |
| EX04-C03 | D08.03 | P21 |
| EX04-C04 | D08.03 | P21 |
| EX04-C05 | D08.04 | P22 |
| EX04-C06 | D10.01 | P22 |
| EX04-C07 | D10.02 | P05 |
| EX04-C08 | D10.03 | P22 |
| EX04-C09 | D10.04 | P23 |
| EX04-C10 | D10.05 | P23 |
| EX04-C11 | D10.06 | P23 |
| EX04-C12 | D10.07 | P24 |
| EX04-C13 | D10.08 | P24 |
| EX04-C14 | D10.04 | P23 |

## Mise en œuvre et contrôles

Les exemples partent de la VM et du snapshot du sujet. Exécuter les tâches utilisateur sous le compte ordinaire. Le prévol de stockage précède toute mutation. Renseigner les variables du sujet depuis les données et consoles approuvées.

[Programmes Bash, unités et opérations de stockage détaillés](../../solution-reference.md)

### Recette EX04-C01 · Profil réseau persistant

Définir nic par la console. never-default interdit de créer la route par défaut et la console garde l’accès si le nouveau profil échoue.

~~~bash
nmcli con add type ethernet ifname "$nic" con-name ex200-ex04 ipv4.method manual ipv4.addresses 10.200.20.21/24 ipv4.never-default yes ipv6.method manual ipv6.addresses fd52:4853:4100:20::21/64 ipv6.never-default yes
nmcli con up id ex200-ex04
ip -br address
ip -4 route
ip -6 route
~~~

### Recette EX04-C02 · Résolution du nom

Définir profile avec le nom du profil actif. Vérifier NSS et chaque réponse directe du DNS d’infra01.

~~~bash
sudo hostnamectl set-hostname ex04.lab.test
nmcli con mod "$profile" ipv4.dns 10.200.20.10 ipv6.dns fd52:4853:4100:20::10
nmcli con up "$profile"
getent ahostsv4 ex04.lab.test
dig @10.200.20.10 ex04.lab.test A +short
dig @fd52:4853:4100:20::10 ex04.lab.test AAAA +short
~~~

### Recette EX04-C03 · Activation durable de SSH

Installer l’unité du modèle commun, adapter son nom et vérifier sa syntaxe. Un oneshot sans RemainAfterExit peut revenir à inactive après succès.

~~~bash
sudo sshd -t
sudo systemctl daemon-reload
sudo systemctl enable --now sshd.service
sudo journalctl -b -u sshd.service --no-pager
~~~

### Recette EX04-C04 · Disponibilité SSH du pair

Travailler depuis le pair indiqué. Vérifier la clé d’hôte ou la source de l’accès, puis consigner résultat nominal et contrôle négatif dans deux familles.

~~~bash
ip -br address
cat /proc/sys/kernel/random/boot_id
# Pour un transfert, comparer sha256sum sur les deux rôles.
~~~

### Recette EX04-C05 · Filtrage des deux sources

Travailler depuis le pair indiqué. Vérifier la clé d’hôte ou la source de l’accès, puis consigner résultat nominal et contrôle négatif dans deux familles.

~~~bash
ip -br address
cat /proc/sys/kernel/random/boot_id
# Pour un transfert, comparer sha256sum sur les deux rôles.
~~~

### Recette EX04-C06 · Ouverture Web dédiée

Confirmer la zone du profil. La commande sans --permanent modifie l’état courant. Le second appel prépare le boot suivant.

~~~bash
sudo firewall-cmd --zone=ex200-ex04 --add-port=18204/tcp
sudo firewall-cmd --permanent --zone=ex200-ex04 --add-port=18204/tcp
sudo firewall-cmd --get-active-zones
~~~

### Recette EX04-C07 · Masque de création

Placer umask 027 dans la configuration de connexion qui s’applique au compte. Vérifier uniquement dans une nouvelle session.

~~~bash
umask
probe=$(mktemp -d)
: >"$probe/file"
mkdir "$probe/dir"
stat -c "%a %F" "$probe/file" "$probe/dir"
rmdir "$probe/dir"
rm -- "$probe/file"
rmdir "$probe"
~~~

### Recette EX04-C08 · Accès SSH par clé

Travailler depuis le pair indiqué. Vérifier la clé d’hôte ou la source de l’accès, puis consigner résultat nominal et contrôle négatif dans deux familles.

~~~bash
ip -br address
cat /proc/sys/kernel/random/boot_id
# Pour un transfert, comparer sha256sum sur les deux rôles.
~~~

### Recette EX04-C09 · Enforcing et permissive

Relever le mode courant et la valeur déclarée. Le passage permissif est réservé à la console isolée en présence de l’évaluateur.

~~~bash
getenforce
grep -E '^SELINUX=' /etc/selinux/config
sudo setenforce 1
sestatus
~~~

### Recette EX04-C10 · Identifier les types

Comparer règle de chemin, processus et type réel. Corriger le type durable si la règle n’existe pas et appliquer restorecon.

~~~bash
ls -Zd -- /srv/ex200-ex04-web/probe.txt
matchpathcon /srv/ex200-ex04-web/probe.txt
ps -eZ | grep httpd_t
matchpathcon -V /srv/ex200-ex04-web/probe.txt
~~~

### Recette EX04-C11 · Restaurer le contexte de chemin

Comparer règle de chemin, processus et type réel. Corriger le type durable si la règle n’existe pas et appliquer restorecon.

~~~bash
ls -Zd -- /srv/ex200-ex04-web/probe.txt
matchpathcon /srv/ex200-ex04-web/probe.txt
ps -eZ | grep httpd_t
sudo restorecon -v -- /srv/ex200-ex04-web/probe.txt
~~~

### Recette EX04-C12 · Port Apache confiné

Vérifier les associations existantes avant d’ajouter une politique et garder le mode enforcing. Comparer les requêtes positives et le refus témoin.

~~~bash
sudo semanage port -a -t http_port_t -p tcp 18204
sudo httpd -t
sudo systemctl reload httpd.service
getenforce
curl --noproxy '*' -i http://10.200.20.21:18204/probe.txt
~~~

### Recette EX04-C13 · Relais inverse restreint

Vérifier les associations existantes avant d’ajouter une politique et garder le mode enforcing. Comparer les requêtes positives et le refus témoin.

~~~bash
sudo setsebool -P httpd_can_network_relay on
sudo httpd -t
sudo systemctl reload httpd.service
getenforce
curl --noproxy '*' -i http://10.200.20.21:18204/relay/probe.txt
~~~

### Recette EX04-C14 · Observer le mode permissif transitoire

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.
