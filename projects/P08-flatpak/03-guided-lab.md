# Observer le remote et son premier commit

## P08-G01

Dans le lab isolé, vérifier le [bundle reconnu](../../infrastructure/repositories/README.md), puis confirmer l’empreinte publique via l’encadrant. En utilisateur ordinaire, déposer la clé publique validée dans un dossier local dont vous maîtrisez le chemin.

```bash
# --user vise le home de l'apprenant. --gpg-import ajoute la clé approuvée à ce remote.
flatpak remote-add --user --gpg-import="$public_key" ex200-flatpak \
    http://10.200.10.10/lab/flatpak/v1
# Colonnes explicites pour constater les deux types de références.
flatpak remotes --user --columns=name,url,options
flatpak remote-ls --user --runtime --columns=ref ex200-flatpak
flatpak remote-ls --user --app --columns=application ex200-flatpak
# ID//stable fixe la branche. N'accepter que les références de lab annoncées.
flatpak install --user ex200-flatpak org.example.Ex200.Inventory//stable
flatpak info --user --show-runtime org.example.Ex200.Inventory
flatpak run --user org.example.Ex200.Inventory
```

La ligne attendue est `EX200 Inventory 1`. La commande de lancement exécute le point d’entrée de l’application et permet de distinguer commit déployé et catalogue seul. Depuis une autre portée, observer des remotes ou des applications différents. Pour répéter le retrait, installer puis désinstaller le témoin Checklist. Contrôler ce qui reste avec `list`. [Référence](02-command-reference.md)
