# Commandes Flatpak

Employer `--user` ou `--system` pour toute opération ciblant une installation. Avant la qualification, relever `flatpak --version` et `flatpak COMMANDE --help` sur la VM.

| Opération | Commande, arguments et résultat |
| --- | --- |
| Inventorier | `flatpak remotes --user --columns=name,url,options` montre les options et URL dans une seule portée. `flatpak list --user --app --columns=application` inventorie les identifiants d’applications installées. `--runtime` sélectionne les runtimes. |
| Ajouter ou modifier un remote | `flatpak remote-add --user --gpg-import=CLÉ NOM URL` associe une clé préalablement vérifiée à l’URL. `flatpak remote-modify --user --url=URL NOM` change la génération servie et conserve l’identité du remote. Comparer les options et les références après le changement. |
| Consulter le catalogue | `flatpak remote-ls --user --app NOM` liste les identifiants disponibles. `flatpak search TERME` dépend de l’index AppStream. Un remote de CLI minimal peut ne rien rendre via search. Comparer avec remote-ls avant de modifier la confiance. |
| Installer et lancer | `flatpak install --user NOM ID//BRANCHE` résout les références et leurs runtimes. Une référence complète inclut l’architecture. `flatpak run --user ID` exécute la commande déclarée dans la sandbox. Une application d’usage courant reste exécutée comme utilisateur ordinaire. |
| Inspecter | `flatpak info --user --show-ref ID` affiche la référence résolue. `--show-origin` relit le remote, `--show-runtime` le runtime associé et `--show-commit` l’identifiant du commit. |
| Mettre à jour | `flatpak update --user ID` récupère le commit actuel du remote configuré. Comparer les identifiants de commit et la sortie applicative avant et après. |
| Retirer | `flatpak uninstall --user ID` retire le déploiement demandé. `flatpak uninstall --user --unused` propose de retirer les références inutilisées. Lire le plan. `flatpak remote-delete --user NOM` retire le remote lorsque les déploiements qui en dépendent ont été traités. |
| Réparer | `flatpak repair --user --dry-run` inspecte les opérations à envisager. Sans dry-run, la réparation peut purger et réinstaller des objets. Consigner ce qu’elle toucherait, et vérifier la disponibilité hors ligne avant d’accepter. |

Lire `man flatpak`, `man flatpak-install`, `man flatpak-remote-modify` et `man flatpak-repair`. Si le runtime manque, relire la référence et le catalogue du remote dans la portée active. Si le résultat apparaît dans la mauvaise portée, vérifier séparément les deux listes et remettre à plat le seul déploiement de lab. [Commandes Flatpak](https://docs.flatpak.org/en/latest/flatpak-command-reference.html)
