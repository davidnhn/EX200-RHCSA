# Construire un compte éphémère

En console de `server01`, vérifier l’identité du lab et la cible active. Confirmer l’absence de `rhcsa-stage` et de `rhcsa-temp`. Choisir un GID local libre en dehors des GID de livraison et le placer dans `gid_temp`.

```bash
sudo groupadd -g "$gid_temp" rhcsa-stage
sudo groupmod -n rhcsa-temp rhcsa-stage
sudo useradd -g rhcsa-temp -M -s /bin/bash rhcsa-temp
sudo usermod -c 'Validation temporaire' rhcsa-temp
getent -s files passwd rhcsa-temp
getent -s files group rhcsa-temp
sudo su -s /bin/bash rhcsa-temp -c 'id'
```

Les deux suppressions retirent des identités actives des fichiers locaux. Vérifier l’absence de processus associés et de fichiers à conserver. Utiliser uniquement les noms de lab. La suppression du compte sans `-r` évite une suppression de fichiers. Consigner les UID et GID relevés, exécuter `sudo userdel rhcsa-temp` puis `sudo groupdel rhcsa-temp`, et vérifier leur absence avec NSS. Si le home n’a pas été créé au départ, privilégier `su` avec une commande ciblée pour la démonstration temporaire. La session en mode connexion de l’analyste est évaluée dans l’autonome.

Avant les autonomes, lire la syntaxe sudoers et essayer `visudo -cf` sur le [fragment de démonstration](configs/rhcsa-ops.sudoers.example), sans l’installer jusqu’à la tâche de délégation.
