# Observer les modes de création

Comme root sur la VM, confirmer les comptes et les groupes P04, puis les droits existants sur `/srv`. Pour un brouillon situé dans votre home, observer le résultat de la commande suivante :

```bash
(umask 0007; mkdir -m 2770 shared-preview; touch shared-preview/note.txt)
stat -c '%a %A %U %G' shared-preview shared-preview/note.txt
namei -l shared-preview/note.txt
```

Le masque s’applique à la création par touch. Le mode explicite du dossier est fourni à mkdir et SGID règle son héritage. Examiner `ls -ld /tmp` et expliquer ce que le bit sticky change pour la suppression par un autre utilisateur. Examiner le mode d’un binaire installé dans la VM avec `stat`, en lecture seule. Décrire ce qu’un SUID éventuel indique. Revenir au répertoire de projet avant les autonomes.
