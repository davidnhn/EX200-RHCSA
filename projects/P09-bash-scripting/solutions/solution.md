# Corrigé P09

Le [script inventory.sh](inventory.sh) traite le guidé et l’autonome. [queue.sh](queue.sh) inverse la condition du challenge. Lire les vérifications dans cet ordre : arité, seuil borné, fichier lisible, format de chacune des lignes et filtre. L’expansion `10#…` définit la base décimale, donc `09` devient 9. Lire la dernière ligne même si read a rendu 1 sans LF. Stocker les productions dans un tableau avant le premier affichage pour que l’erreur de format ne laisse aucun rapport partiel.

```bash
# Les deux premiers arguments sont le seuil et la source ; les suivants gardent leurs espaces.
bash deliver/inventory.sh 5 stock.tsv 'prise B' isolant
# Le statut est lu immédiatement. Vérifier séparément stdout et stderr.
printf 'code=%s\n' "$?"
```

P09-I01. Remplacer le parcours de `$@` nu par les arguments cités séparément. P09-I02. Ajouter la condition de dernière ligne et différer l’émission du résultat. Rejouer avec fichier vide, valeur invalide, numéro préfixé par zéro, argument manquant et chemin introuvable. Vérifier le contrat avec le validateur depuis le dossier projet.
