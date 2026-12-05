# Construire un rapport à partir d’observations fiables

## P10-G01

Depuis `server01` pris dans le lab, comparer tailles de blocs et occupation avec un répertoire témoin. Les commandes lisent l’état.

```bash
# --json préserve la structure et --output fixe le contrat de lecture.
lsblk --json --output NAME,SIZE,TYPE,MOUNTPOINTS
# df choisit une colonne du montage. Du résume les blocs d'un chemin.
df --output=pcent -- /
du -sk -- "$workspace/inspect"
# Préserver tout nom de fichier à travers NUL, y compris les espaces.
while IFS= read -r -d '' file; do
    stat -c '%a:%u:%g %n' -- "$file"
done < <(find "$workspace/inspect" -type f -print0)
```

Dans un script complet, vérifier aussi le code du producteur find. Une substitution de processus permet de traiter le flux, mais sa réussite n’est pas automatiquement celle de la boucle. Pour compter les alertes, séparer le premier champ avec `awk -F '[|]'` et rendre un nombre, même à zéro. Comparer `grep -xF` puis `sed -nE` pour la recherche d’un paramètre et l’extraction de sa valeur. Pour systemctl, lire sortie et code avant de décider que l’unité est inactive.

Construire `deliver/audit.sh` selon le [contrat](04-independent-lab.md). En VM identifiée, la [sonde HTTP de correction](solutions/probe-peer.sh) illustre la capture explicite du service du lab. L’apprenant peut reproduire cette capture manuellement. Les doubles de recette ne contactent aucun hôte.
