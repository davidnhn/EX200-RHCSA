# Le shell et l’espace de noms

Bash analyse la syntaxe, réalise les expansions puis localise l’exécutable. Une variable non protégée peut subir découpage par IFS et expansion des motifs. Les guillemets simples préservent les caractères littéraux. Les doubles permettent par exemple l’expansion de variable tout en gardant l’argument unique. Un motif dans `find -name` est interprété par find s’il est protégé du shell. Un nom qui ressemble à une option doit être précédé de `--` ou désigné par un chemin commençant par `./`.

`PATH` est une liste ordonnée de répertoires. La résolution tient aussi compte des alias, fonctions, builtins et chemins mis en cache. `type -a` décrit ces candidats. Observer les écarts entre un shell de connexion et une invocation Bash simple avant d’éditer un profil.

Le FHS distingue les outils et bibliothèques distribués dans `/usr`, les configurations de l’hôte dans `/etc`, les données de services dans `/srv`, leurs états variables dans `/var` et les répertoires utilisateur dans `/home`. `/proc` et `/sys` exposent des vues du noyau. Sous RHEL, la fusion de `/usr` rend plusieurs chemins historiques accessibles par liens. Observer avec `readlink`.

Un répertoire associe les noms à des inodes. Un lien physique ajoute un nom au même inode sur le même système de fichiers. Un lien symbolique a son propre inode et mémorise un chemin. Le chemin relatif est résolu depuis le répertoire du lien quand on l’ouvre. L’inode porte le mode et la propriété. Lire un nom sous un répertoire exige notamment le droit de traversée. Une édition avec remplacement peut donner un nouvel inode même si le nom final reste le même.
