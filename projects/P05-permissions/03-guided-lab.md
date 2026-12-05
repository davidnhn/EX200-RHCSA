# Observer les modes de création

## P05-G01

Dans le home de l’apprenant, choisir un nom de brouillon neuf. Utiliser un sous-shell pour garder le masque courant de la session.

```bash
(
  # Le masque retire des permissions aux demandes habituelles de création.
  umask 0007
  # -m fixe explicitement le mode du conteneur avec SGID.
  mkdir -m 2770 -- shared-preview
  # La redirection sollicite le mode ordinaire 0666. mkdir demande 0777 ici.
  printf '%s\n' témoin >shared-preview/note.txt
  mkdir -- shared-preview/child
)
# -c sélectionne mode octal, symbolique, owner et group.
stat -c '%a %A %U %G' -- shared-preview shared-preview/note.txt shared-preview/child
# -l explique les permissions de tous les composants jusqu'au fichier.
namei -l -- shared-preview/note.txt
```

Comparer les modes observés avec 0660 et 2770. Refaites le calcul avec 0027. Si SGID a été écarté par le système, vérifier le groupe du parent et vos groupes effectifs. Un test par root masque de nombreux refus DAC. Comparer le bit sticky observé via `ls -ld /tmp` au mode d’un binaire installé affiché par `stat`, en lecture seule. L’autonome et le challenge commencent sur des snapshots propres avec les trois identités P04.
