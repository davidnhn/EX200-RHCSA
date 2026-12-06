# Fichier lisible par Unix mais refusé à Apache

## P23-G01

Dans server01 isolée, préparer le snapshot de l’exercice et le vrai httpd de RHEL, actif sur 80 pour la console. Créer /var/www/html/ex200-p23-guided/probe.txt, contenu EX200 P23 guided avec retour à la ligne, mode 0644 et parents traversables. Vérifier httpd_t, getenforce et matchpathcon. Depuis le client local, constater d’abord HTTP 200.

```bash
url=http://127.0.0.1/ex200-p23-guided/probe.txt
# Le fichier unique de séance reste lisible par son mode Unix.
ls -lZ -- "$witness"
sudo chcon -t user_home_t "$witness"
curl --noproxy '*' -sS -o /dev/null -w '%{http_code}\n' --max-time 4 "$url"
sudo ausearch --start boot -m AVC -i
```

Définir witness au chemin exact du jeu. Avant la requête, relever le boot avec `cat /proc/sys/kernel/random/boot_id` et le début avec `date +%s`. Relever la réponse 403 et l’AVC, puis exécuter `validate.sh LAB_ID UUID_DMI guided --denied BOOT_ID EPOCH_DEBUT` dans les 180 secondes. Conserver l’inode, le chemin complet, le domaine source, le type cible et le numéro d’événement. Pour observer le contraste de politique, confirmer le snapshot, la console et le réseau isolé, puis lancer un court test local avec retour automatique à enforcing.

```bash
sudo bash -c 'set -e; trap "/usr/sbin/setenforce 1" EXIT; /usr/sbin/setenforce 0; /usr/sbin/getenforce; /usr/bin/curl --noproxy "*" --max-time 4 --fail "$1"' bash "$url"
getenforce
```

Si le retour final n’est pas Enforcing, le rétablir immédiatement depuis la console et suspendre la séance. La mutation temporaire affecte l’ensemble du noyau de l’invité. Réparer ensuite le fichier avec restorecon -v, contrôler matchpathcon -V, relire en vrai HTTP, puis recommencer après un reboot normal en enforcing. Aucun passage à disabled n’est nécessaire.
