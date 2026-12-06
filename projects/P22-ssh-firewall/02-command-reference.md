# Sondes et commandes attendues

| Besoin | Syntaxe et résultat |
| --- | --- |
| Clé locale | ssh-keygen -t ed25519 -f CHEMIN choisit l’algorithme et l’emplacement. Garder le fichier sans .pub privé, protégé par une phrase secrète quand compatible avec le mode de test. Utiliser une paire de sonde jetable dédiée en mode batch et séparer l’opération d’un compte ordinaire. |
| Identifier l’hôte | Sur la console, ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub -E sha256 présente l’empreinte. ssh-keyscan -t ed25519 HOTE peut recueillir la clé candidate, à comparer avec l’empreinte indépendante avant de créer known_hosts. |
| Transférer | ssh-copy-id -i CLE.pub utilisateur@HOTE ajoute la clé publique, après établissement de l’identité hôte et d’un accès initial autorisé. Une console peut préparer le compte et le fichier quand l’authentification par mot de passe est fermée. |
| Agent | ssh-agent fournit un socket de session. ssh-add CHEMIN charge une clé dans cet agent, -l liste les empreintes, -d retire une clé. Le test strict fixe IdentityAgent=none et la clé par -i. |
| Tester le compte | ssh -4 ou -6, -F /dev/null, -i CLE et -o BatchMode=yes, IdentitiesOnly=yes, StrictHostKeyChecking=yes, PreferredAuthentications=publickey définissent la famille, l’identité et les méthodes. UserKnownHostsFile pointe sur le pin du lab. Demander id -un et id -u. |
| Configurer sshd | sudo sshd -t puis sudo sshd -T -C user=…,host=…,addr=… vérifient syntaxe et settings par contexte. sudo systemctl reload sshd applique la configuration. journalctl -b -u sshd rend le contexte des connexions actuelles. |
| Zones | firewall-cmd --state, --get-active-zones, --get-default-zone, --list-all et --list-all-zones observent les zones et leur contenu. --zone=ZONE cible leur portée. |
| Services et ports | --add-service=ssh et --remove-service=ssh modifient un service nommé. --add-port=NUM/tcp et --remove-port=NUM/tcp travaillent sur un port et protocole. --add-source=CIDR rattache une source à une zone, ce qui peut changer la zone effectivement choisie. |
| Règles fines | --add-rich-rule='rule family="ipv6" source address="…/128" service name="ssh" accept' autorise un hôte. Adapter IPv4 en /32. Priorité et cible de la zone déterminent le reste. |
| Persistance | --permanent édite le disque. --reload recharge et peut faire perdre l’accès si la règle n’est pas conservée. --runtime-to-permanent exporte tout le runtime. Toujours relire les deux vues et tester les pairs. |

**EX200.** Clés SSH, filtrage, zones et persistance. **Compléments.** Priorités, agent et corrélation des journaux authentification/réseau.
