# Correction P03

```bash
mkdir -- deliver restore received
tar -czf deliver/case.tar.gz -C source .
tar -cjf deliver/case.tar.bz2 -C source .
tar -tzf deliver/case.tar.gz
tar -xzf deliver/case.tar.gz -C restore -- ./conf/app.ini
sha256sum source/conf/app.ini restore/conf/app.ini
scp -F state/ssh_config deliver/case.tar.gz p03-peer:inbox/case.tar.gz
ssh -F state/ssh_config p03-peer 'chmod 600 inbox/case.tar.gz && sha256sum inbox/case.tar.gz && stat -c %a inbox/case.tar.gz'
sha256sum deliver/case.tar.gz
sftp -F state/ssh_config p03-peer
```

Dans la session SFTP, depuis le workspace, récupérer avec `get peer.txt received/peer.txt`, puis quitter avec `bye`. Contrôler les chemins avec `pwd` et `lpwd`. Lancer la validation avec `--remote`.

Incident 1. La sélection est une correspondance des noms de membres. Employer le préfixe `./` affiché par le catalogue et contrôler la restauration dans un répertoire vide. Incident 2. Le message peut indiquer un fichier et un numéro de ligne. Comparer l’empreinte avec la console et déterminer la raison du changement. Une clé effectivement renouvelée peut être enregistrée dans le fichier dédié après vérification. Vérifier la connexion en mode strict avec la clé approuvée. Maintenir une référence d’empreinte distincte du réseau.
