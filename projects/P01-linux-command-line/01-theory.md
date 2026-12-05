# Le shell et l’espace de noms

Bash analyse la syntaxe, réalise les expansions puis localise l’exécutable. Une variable non protégée peut subir découpage par IFS et expansion des motifs. Les guillemets simples préservent les caractères littéraux. Les doubles permettent par exemple l’expansion de variable tout en gardant l’argument unique. Un motif dans `find -name` est interprété par find s’il est protégé du shell. Un nom qui ressemble à une option doit être précédé de `--` ou désigné par un chemin commençant par `./`.

`PATH` est une liste ordonnée de répertoires. La résolution tient aussi compte des alias, fonctions, builtins et chemins mis en cache. `type -a` décrit ces candidats. Observer les écarts entre un shell de connexion et une invocation Bash simple avant d’éditer un profil.

Le FHS distingue les outils et bibliothèques distribués dans `/usr`, les configurations de l’hôte dans `/etc`, les données de services dans `/srv`, leurs états variables dans `/var` et les répertoires utilisateur dans `/home`. `/proc` et `/sys` exposent des vues du noyau. Sous RHEL, la fusion de `/usr` rend plusieurs chemins historiques accessibles par liens. Observer avec `readlink`.

Un répertoire associe les noms à des inodes. Un lien physique ajoute un nom au même inode sur le même système de fichiers. Un lien symbolique a son propre inode et mémorise un chemin. Le chemin relatif est résolu depuis le répertoire du lien quand on l’ouvre. L’inode porte le mode et la propriété. Lire un nom sous un répertoire exige notamment le droit de traversée. Une édition avec remplacement peut donner un nouvel inode même si le nom final reste le même.

## FHS, VFS et résolution

Le FHS indique où placer les fichiers. Le VFS fournit au noyau une interface commune aux systèmes de fichiers. À chaque composant du chemin, une entrée de répertoire associe un nom à un inode du montage courant. Le noyau peut réutiliser cette association dans le cache de dentries. Lors d’un franchissement de montage, il passe à l’arborescence du système monté. Un numéro d’inode est local à un système de fichiers. Comparer les inodes avec la paire périphérique et inode.

```mermaid
flowchart LR
    A["archive/document"] --> N["inode : mode, UID, GID, blocs"]
    B["deliver/copy.txt"] --> N
    C["deliver/latest"] --> L["inode du lien"]
    L --> D["texte ../archive/document"]
    D -. résolution depuis deliver .-> A
```

Supprimer un nom fait baisser le compteur de liens. Un autre nom du même inode reste valide. Un processus qui a gardé le fichier ouvert peut continuer à l’utiliser. Un lien symbolique peut devenir pendant et la traversée de ses parents requiert `x` à chaque niveau.

## Ordre des expansions

Bash lit les mots et les opérateurs avant les expansions. Il traite les accolades, le tilde, les expansions de paramètres, les substitutions de commande et l’arithmétique. Le découpage par IFS et le globbing suivent quand le contexte les permet. La suppression des guillemets intervient à la fin. Un pipe stocké dans une variable devient un caractère d’argument, la syntaxe a déjà été analysée. Avec `"$name"`, les guillemets préservent les espaces. Avec `'a[1].txt'`, les crochets restent littéraux.

Un nom explicite avec une barre oblique indique un chemin. Pour un nom simple, comparer les alias, fonctions, builtins et exécutables avec `type -a NOM`. Consulter le cache avec `hash -t NOM` quand un changement de PATH n’a pas l’effet attendu.
