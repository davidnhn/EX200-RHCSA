# Construire un profil double pile

## P21-G01

Dans VirtualBox, garder server01, server02 et infra01 dans rhcsa-lab. Exécuter le prévol d’isolation du socle et disposer de la console et du snapshot. Dans server01, comparer ifname et MAC au relevé VirtualBox avant d’ajouter ou activer un profil. Enregistrer l’UUID généré et garder le profil initial pour la restauration. Les adresses de l’architecture restent 10.200.10.11/24 et fd52:4853:4100:10::11/64.

```bash
# Choisir la seule carte validée puis enregistrer l'UUID du nouveau profil.
sudo nmcli connection add type ethernet ifname "$iface" con-name ex200-p21-guided
sudo nmcli connection modify uuid "$uuid" 802-3-ethernet.mac-address "$mac" \
    connection.autoconnect yes ipv4.method manual ipv4.addresses 10.200.10.11/24 \
    ipv6.method manual ipv6.addresses fd52:4853:4100:10::11/64 \
    ipv4.gateway "" ipv6.gateway "" ipv4.never-default yes ipv6.never-default yes \
    ipv4.dns 10.200.10.10 ipv6.dns fd52:4853:4100:10::10 \
    ipv4.dns-search lab.test ipv6.dns-search lab.test
# Depuis la console, activer ce profil et vérifier UUID et adresses observés.
sudo nmcli connection up uuid "$uuid"
sudo hostnamectl set-hostname p21-guided.lab.test
```

Désactiver l’autoconnect du seul profil de référence qui concurrence le profil attendu, après avoir enregistré la valeur initiale. Garder les adresses et le lien internes même si le nom statique change. Sur infra01, ajouter le [complément dnsmasq](configs/dnsmasq-p21.conf.example) au profil local, vérifier dnsmasq --test et constater l’écoute sur IPv4 et IPv6. Sur server01 comparer NSS et DNS direct avec le même nom. Examiner les lignes DNS reçues, le fichier resolv.conf et les routes des deux familles. Activer sshd.service au boot et vérifier son écoute et une vraie bannière depuis server02 pour chacune des familles. Cette sonde ne réalise pas d’authentification. Après reboot, ne réactiver manuellement aucun service ni profil avant les preuves.
