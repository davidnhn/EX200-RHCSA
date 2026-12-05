# Correction P03

Préparer la clé hôte approuvée et le fichier client dans le workspace. À chaque séance, l’encadrant installe le bon témoin distant et réserve un dépôt sans reste d’une séance précédente.

```bash
mkdir -- deliver restore received
# Même arbre, deux compresseurs : -z gzip, -j bzip2. -C précède le membre .
tar -czf deliver/case.tar.gz -C source .
tar -cjf deliver/case.tar.bz2 -C source .
# -t liste le nom exact. Citer intégralement le membre d'un chemin complexe.
tar -tzf deliver/case.tar.gz
member='./conf/backend.ini'
tar -xzf deliver/case.tar.gz -C restore -- "$member"
sha256sum "source/$member" "restore/$member"
# -F charge la configuration qui épingle la clé. ALIAS:CHEMIN désigne la cible distante.
scp -F state/ssh_config deliver/case.tar.gz p03-peer:inbox/case.tar.gz
# Quotes simples : HOME et l'exécution de stat appartiennent au pair.
ssh -F state/ssh_config p03-peer 'chmod 600 "$HOME/inbox/case.tar.gz" &&
  sha256sum "$HOME/inbox/case.tar.gz" && stat -c "%U %a" "$HOME/inbox/case.tar.gz"'
sha256sum deliver/case.tar.gz
sftp -F state/ssh_config p03-peer
```

Dans le challenge, donner `./conf/relay [final].ini` à `member`. Dans SFTP, utiliser `pwd`, `lpwd`, `get peer.txt received/peer.txt`, puis `bye`. Confirmer l’égalité des empreintes, le compte propriétaire et 0600. Le validateur distant contrôle cet état, tandis que l’observation des commandes atteste la manipulation des outils.

P03-I01. Adapter le membre sélectionné au catalogue, dans un répertoire de restauration vide. P03-I02. Comparer la clé avec sa source de console, examiner l’origine du changement et reconduire la clé validée seulement si son renouvellement est confirmé. Garder la vérification stricte active.
