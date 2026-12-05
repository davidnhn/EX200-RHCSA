# Cycle de vie temporaire

## P04-G01

En console de `server01`, confirmer le profil de lab et la cible active. Vérifier qu’aucun utilisateur ou groupe `rhcsa-temp` et aucun groupe `rhcsa-stage` n’existe. Choisir un GID local libre en dehors des plages livrées. Capturer l’absence et les preuves intermédiaires indiquées dans la [fiche d’observation](tests/README.md).

```bash
# -g fixe le GID choisi et -n change ensuite le nom tout en gardant ce GID.
sudo groupadd -g "$gid_temp" rhcsa-stage
sudo groupmod -n rhcsa-temp rhcsa-stage
# -g sélectionne le groupe principal, -M omet le home et -s fixe le shell.
sudo useradd -g rhcsa-temp -M -s /bin/bash rhcsa-temp
# -c modifie uniquement le commentaire du compte.
sudo usermod -c 'Validation temporaire' rhcsa-temp
# -s files force la consultation locale. id est exécuté sous le compte cible.
getent -s files passwd rhcsa-temp
getent -s files group rhcsa-temp
sudo su -s /bin/bash rhcsa-temp -c 'id'
```

La suppression retire les entrées de comptes. Contrôler qu’aucun processus et aucun fichier utile n’en dépendent. Retirer le compte sans `-r`, puis le groupe avec `sudo userdel rhcsa-temp` et `sudo groupdel rhcsa-temp`. `getent -s files` doit ensuite retourner 2 pour chaque nom. L’absence finale complète les observations déjà capturées. Enfin, analyser le [fragment sudoers](configs/rhcsa-ops.sudoers.example) avec `visudo -cf`, où `-c` vérifie et `-f` choisit le fichier. Conserver la phase guidée distincte des comptes permanents.
