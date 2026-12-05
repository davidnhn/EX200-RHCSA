# Challenge P01 · Gel de version

## P01-C01

Temps conseillé **20 minutes**, jeu `challenge`. DOCUMENT vaut `patch & plans.txt`, CONFIG vaut `release [2].conf` et RETRAIT vaut `-v1 old.txt`. Remplacer `STATUS=queued` par `STATUS=released` et livrer la note en mode 0644. L’arborescence doit fonctionner lorsqu’on la déplace en bloc.

Livrer `deliver/inventory.txt`, l’inventaire initial des trois fichiers ordinaires `.txt` sous `incoming`, chemins relatifs en ordre C. Copier DOCUMENT et CONFIG dans `archive` et y déplacer RETRAIT en conservant les octets. Laisser `incoming/ops/notes.txt` intact et livrer `deliver/notes.txt` avec le nouveau STATUS et le mode demandé.

Créer `deliver/copy.txt`, lien physique du DOCUMENT archivé, et `deliver/latest`, lien symbolique relatif vers ce document. Ajouter `deliver/documentation.txt` avec quatre lignes préfixées `man: `, `info: `, `apropos: ` et `doc: `. Les trois premières expliquent où retrouver la syntaxe de copie ou recherche. La dernière indique le chemin absolu d’un fichier réellement lisible sous `/usr/share/doc`.

[Indices facultatifs](hints.md)
