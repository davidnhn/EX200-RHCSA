# Installer et qualifier server01

1. Sous Windows, vérifier la RAM et l’espace, l’inventaire VirtualBox et WSL. Consulter la [procédure](../../infrastructure/virtualbox/README.md), puis confirmer VM arrêtée, firmware UEFI, trois VDI aux bons ports et lecteur optique.
2. Télécharger le DVD RHEL 10 x86_64 depuis [Red Hat](https://developers.redhat.com/products/rhel/download), vérifier le SHA-256 officiel et attacher l’ISO. Installer RHEL en mode minimal avec un compte apprenant local. Affecter seulement le disque de 30 Gio. Une installation réinitialise les partitions du disque sélectionné. Identifier sa capacité avant de lancer l’opération. Si la souscription est nécessaire, utiliser uniquement l’interface Red Hat, avec NAT temporaire sans redirection. Retirer NAT et support d’installation avant le snapshot.
3. En console, vérifier `cat /etc/redhat-release`, `systemd-detect-virt --vm` et `/lib64/ld-linux-x86-64.so.2 --help`. Relever la mention x86-64-v3 prise en charge par l’invité. Si le démarrage échoue, ne pas déduire le niveau CPU du seul nom du processeur hôte. Arrêter normalement et créer le snapshot `base-rhel10` avant la configuration des services et profils.
4. Reporter le nom d’interface et le MAC dans l’inventaire local. Dans ces exemples, remplacer les variables par les valeurs identifiées. Le profil de formation appartient à la seule carte interne.

   ```bash
   sudo hostnamectl set-hostname server01.lab.test
   sudo nmcli connection add type ethernet ifname "$iface" con-name rhcsa-training \
       ipv4.method manual ipv4.addresses 10.200.10.11/24 ipv4.never-default yes \
       ipv6.method manual ipv6.addresses fd52:4853:4100:10::11/64 ipv6.never-default yes
   sudo nmcli connection up rhcsa-training
   ```

   `ifname` lie le profil à la carte, `manual` définit des adresses statiques et `never-default` exclut ce profil de la sélection de passerelle. Vérifier que les anciens profils DHCP ne s’activent pas sur cette carte. Utiliser temporairement `/etc/hosts` avec les adresses du profil pour les exercices immédiats. Déclarer le DNS interne du profil après mise en service d’`infra01`. Reporter l’ordre de sélection avec `nmcli connection show`.
5. Confirmer l’UUID DMI avec `sudo cat /sys/class/dmi/id/product_uuid`. Une fois la corrélation validée par l’opérateur, créer la marque locale. Choisir un identifiant de lab d’au moins 12 caractères alphanumériques, tirets ou soulignés. Remplacer la valeur de `role` pour chaque VM.

   ```bash
   printf '%s\n' "$lab_id" "$role" "${dmi_uuid,,}" |
       sudo install -m 0600 -o root -g root /dev/stdin /etc/rhcsa-lab-id
   ```

   Installer ensuite la projection publique du même triplet, sous la seule responsabilité de root. Elle ne contient ni clé ni secret.

   ```bash
   printf '%s\n' "$lab_id" "$role" "${dmi_uuid,,}" |
       sudo install -m 0644 -o root -g root /dev/stdin /etc/rhcsa-lab-public-id
   ```

6. Relever `ID_PATH` et le lien by-id de chaque VDI d’exercice. Lancer `sudo bash scripts/validate.sh LAB_ID server01 DMI_UUID INTERFACE MAC IPV4_CIDR IPV6_CIDR BY_ID 8589934592 ID_PATH` depuis P00. Fournir les deux triplets distincts sur server01 et exam01. Aucun triplet n’est accepté sur server02 et infra01. Prendre chaque capacité, chemin et ID_PATH dans le relevé propre au disque. Garder les sorties anonymisées.
7. Préparer les [services du socle](configs/services.md) sur `infra01` et la cible SSH sur `server02`. Depuis le pair, vérifier les connexions IP et la résolution locale. Tester en VM la décision de routage avec `ip -4 route get 192.0.2.1` et `ip -6 route get 2001:db8:ffff::1`. Ces requêtes de route n’expédient aucun paquet. Les deux doivent échouer sur le profil isolé. Capturer la preuve du premier démarrage, redémarrer puis utiliser les deux preuves comme indiqué dans le protocole de persistance. Garder la recette hors ligne du prochain lot pour le snapshot `offline-ready`.

Consulter la [qualification des deux premières VM](../../docs/qualification-rhel10.md) et le [protocole de persistance](../../docs/vm-validation.md).
