# Corrigé P10

Le [script audit.sh](audit.sh) isole la collecte et son verdict. Les tests obtiennent des observations nominales, des dérives, un code d’erreur du service et un format disque incohérent. Pour le jeu réel dans la VM, exécuter depuis le workspace avec les données et le compte correspondant à l’état prévu.

```bash
# Redirection du shell : conserver le rapport en local sans mélanger le diagnostic.
code=0
bash deliver/audit.sh policy.tsv inspect >report.tsv 2>diagnostics.txt || code=$?
printf 'statut=%s\n' "$code"
```

`audit.sh` utilise `mapfile -t` pour compter les lignes du profil sans LF, puis compare le résultat du découpage avec la ligne entière pour détecter les champs écrasés par IFS. `--output=pcent` évite de parser une table multi-colonnes. L’expansion décimale avec `10#` ne traite que les chiffres déjà validés. La RFC d’interface distingue dérive et échec d’observation. `printf` ajoute les tabulations et ne publie qu’après validation des appels.

P10-I01. Capturer `state=$(systemctl is-active "$unit") || rc=$?` et comparer ensemble code et texte. P10-I02. Ancrer le format disque sous `[[ ... =~ ... ]]` après le contrôle de l’exécution. Réserver un verdict ENV si la sortie ne permet plus de calculer. La [sonde HTTP](probe-peer.sh) borne l’URL et les délais et compare l’identité publique de server01. La produire séparément depuis le lab pour rafraîchir le témoin, puis conserver son horodatage dans la preuve manuelle.
