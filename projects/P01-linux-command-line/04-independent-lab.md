# Autonome P01 · Recette réseau

## P01-E01

Jeu `autonomous`, durée indicative de 35 minutes. DOCUMENT vaut `recette 07.txt`, CONFIG vaut `routing [green].conf` et RETRAIT vaut `-retired.txt`. Remplacer `STATUS=hold` par `STATUS=approved` et livrer la note en mode 0600.

Livrer `deliver/inventory.txt`, l’inventaire initial des trois fichiers ordinaires `.txt` sous `incoming`, chemins relatifs en ordre C. Copier DOCUMENT et CONFIG dans `archive` et y déplacer RETRAIT en conservant les octets. Laisser `incoming/ops/notes.txt` intact et livrer `deliver/notes.txt` avec le nouveau STATUS et le mode demandé.

Créer `deliver/copy.txt`, lien physique du DOCUMENT archivé, et `deliver/latest`, lien symbolique relatif vers ce document. Ajouter `deliver/documentation.txt` avec quatre lignes préfixées `man: `, `info: `, `apropos: ` et `doc: `. Les trois premières expliquent où retrouver la syntaxe de copie ou recherche. La dernière indique le chemin absolu d’un fichier réellement lisible sous `/usr/share/doc`.

[Indices facultatifs](hints.md)
