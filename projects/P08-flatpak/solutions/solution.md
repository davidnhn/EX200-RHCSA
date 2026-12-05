# Correction P08

Pour l’autonome, choisir la portée système et l’application Checklist. Le challenge emploie `--user` sans sudo et vise Relay. Ne modifier que le remote et les applications de l’exercice.

```bash
id=org.example.Ex200.Checklist
# --system sélectionne /var/lib/flatpak. Le lancement reste sous l'utilisateur courant.
sudo flatpak remote-add --system --gpg-import="$public_key" ex200-flatpak \
    http://10.200.10.10/lab/flatpak/v1
sudo flatpak install --system ex200-flatpak "$id//stable"
flatpak info --system --show-commit "$id"
# Modifier l'URL conserve la même origine et la clé importée.
sudo flatpak remote-modify --system --url=http://10.200.10.10/lab/flatpak/v2 ex200-flatpak
sudo flatpak update --system "$id"
flatpak info --system --show-commit "$id"
flatpak info --system --show-runtime "$id"
flatpak run --system "$id"
```

Retirer ensuite le témoin Inventory après avoir constaté son installation. L’opération retire un déploiement de lab. Relire le plan proposé avant de confirmer `flatpak uninstall`. Rejouer `list` dans les deux portées. Dans le challenge, comparer la vue `missing-runtime` à v2 dans un compte propre, puis réinstaller à partir de la vue complète.

P08-I01. Interroger explicitement la portée où le remote doit être enregistré. Corriger l’ID si le catalogue fournit une référence différente de la saisie. P08-I02. Prouver l’absence du runtime dans la vue incomplète avec `remote-ls --runtime`. Revenir au dépôt signé complet et vérifier la présence du runtime avant de relancer. Une mise à jour vérifiée relève deux commits distincts et un lancement CLI réussi. Ne pas traiter une troisième portée ou un runtime étranger comme solution.
