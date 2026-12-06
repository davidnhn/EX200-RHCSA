# Autoriser server02 sur le seul segment interne

## P22-G01

Sur un snapshot réseau dédié, disposer des consoles server01, server02 et infra01. Refaire le prévol P00 et observer P21. Sur server01 préparer ex200-ssh-guided d’UID 45221 avec /home/ex200-ssh-guided en 0700, .ssh en 0700 et authorized_keys en 0600, tous détenus par le compte. Créer sur server02 une paire autorisée et une paire témoin indépendante. Installer seulement la clé publique autorisée dans le compte. Rapprocher l’empreinte de la clé hôte recueillie en console et créer une seule ligne known_hosts en 0600 pour 10.200.10.11,fd52:4853:4100:10::11 avec la clé approuvée. Conserver les clés privées et le fichier local hors dépôt. Les deux fichiers privés du test et le pin doivent appartenir au compte client.

Appliquer le [drop-in du lab](configs/ssh-lab.conf.example) selon la précédence de l’invité. Vérifier par sshd -t et sshd -T -C pour le compte et les quatre adresses sources. Recharger sshd seulement après cette vérification.

Créer ex200-p22 avec cible DROP, puis rattacher le profil NetworkManager inventorié à cette zone. Préserver une console avant l’activation. Garder le forwarding désactivé et les listes de services et ports vides à l’échelle de la zone. Autoriser seulement via les deux rich rules :

```bash
# Sur server01 qualifié. Les règles permanentes ne prennent effet qu'au reload.
sudo firewall-cmd --permanent --new-zone=ex200-p22
sudo firewall-cmd --permanent --zone=ex200-p22 --set-target=DROP
sudo firewall-cmd --permanent --zone=ex200-p22 --remove-forward
sudo firewall-cmd --permanent --zone=ex200-p22 \
    --add-rich-rule='rule family="ipv4" source address="10.200.10.12/32" service name="ssh" accept'
sudo firewall-cmd --permanent --zone=ex200-p22 \
    --add-rich-rule='rule family="ipv6" source address="fd52:4853:4100:10::12/128" service name="ssh" accept'
sudo firewall-cmd --reload
# Associer le profil réellement inventorié à cette zone et le réactiver depuis la console.
sudo nmcli connection modify uuid "$profile" connection.zone ex200-p22
sudo nmcli connection up uuid "$profile"
sudo firewall-cmd --zone=ex200-p22 --list-all
```

Observer la zone réellement associée à la carte, le socket et l’état déclaré. Depuis server02 utiliser les deux clés avec le pin pour les deux familles. Depuis infra01 constater la source de chaque route, le refus par non-réponse et la disponibilité simultanée depuis server02. Relire le journal de sshd. Dans le snapshot de ce projet, les autres services doivent rester fermés sur cette zone dédiée.
