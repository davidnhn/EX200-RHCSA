# Préparer une archive et l'accès au pair

## P03-G01

Dans le workspace `guided`, préparer un brouillon local. L’archive reste hors du répertoire source.

```bash
mkdir scratch
# -c crée, -f nomme l'archive, -C change de dossier avant de traiter le membre .
tar -cf scratch/preview.tar -C source .
# -c sur l'outil de compression écrit stdout et conserve le fichier d'entrée.
gzip -c scratch/preview.tar > scratch/preview.tar.gz
bzip2 -c scratch/preview.tar > scratch/preview.tar.bz2
# -c sur les décompresseurs rend le flux, comparé par cmp (- : entrée standard).
gunzip -c scratch/preview.tar.gz | cmp -- scratch/preview.tar -
bunzip2 -c scratch/preview.tar.bz2 | cmp -- scratch/preview.tar -
# -t lit le catalogue et -z sélectionne gzip.
tar -tzf scratch/preview.tar.gz
```

Comparer les deux empreintes et le catalogue. En console de `server02`, relever `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub -E sha256`. `-l` affiche l’empreinte, `-f` choisit le fichier et `-E` choisit son format. Relever séparément l’UUID DMI dans l’inventaire. Créer le dossier `state` dans le workspace. Sur `server01`, demander une clé ED25519 candidate par `ssh-keyscan -T 5 -t ed25519 server02.lab.test`. `-T 5` borne l’attente et `-t` choisit le type. Après comparaison depuis la console, conserver une seule ligne pour `server02.lab.test` dans `state/known_hosts`.

Générer la clé utilisateur avec `ssh-keygen -t ed25519 -f ~/.ssh/rhcsa_p03`. `-f` sélectionne la paire locale, le tilde non cité est développé par Bash. Faire ajouter seulement le fichier public au compte de lab. Dériver le [fichier client](configs/ssh_config.example) dans `state/ssh_config` en ajustant le chemin absolu de `known_hosts` à ce workspace. Vérifier la connexion via `ssh -F state/ssh_config p03-peer 'hostname -f; id -un'`. `-F` sélectionne le fichier client et les quotes protègent la commande destinée au pair. Une empreinte divergente se résout en console. [Référence](02-command-reference.md)
