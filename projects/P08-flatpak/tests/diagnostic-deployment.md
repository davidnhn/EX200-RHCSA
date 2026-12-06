# Diagnostic d’un déploiement Flatpak

## Point de départ observé sous WSL

Avec Flatpak 1.14.6 et OSTree 2024.5, l’ajout utilisateur du dépôt signé local a abouti. OSTree a affiché l’empreinte prévue. Le catalogue a listé les applications et le runtime complet. Lors de l’installation de Inventory, Flatpak a trouvé le runtime requis et a affiché les étapes 1/2 puis 2/2 avant l’erreur :

~~~text
Error: Could not connect: No such file or directory
error: Failed to install org.example.Ex200.Inventory: Could not connect: No such file or directory
~~~

Le premier essai sous dbus-run-session signalait également que /mnt/wslg/runtime-dir était inscriptible par d’autres utilisateurs (mode 0777). Un deuxième essai avec un répertoire XDG_RUNTIME_DIR privé et une session D-Bus dédiée a produit la même erreur de déploiement. La cause exacte demeure indéterminée. Le canal incomplet, en installation vierge, a échoué plus tôt avec le runtime absent. [Observations du lot 3](../../../reports/lot-03.md)

## Localiser le défaut dans RHEL 10

Sur la VM qualifiée, confirmer la provenance des RPM du client puis leurs versions. Préparer un compte ordinaire et deux snapshots vierges, un pour chaque portée. Les journaux, chemins de socket et sorties verbeuses restent locaux. Pour une lecture systématique, utiliser la même commande et la même borne de temps avant et après correction. Après un premier échec, vérifier l’état effectivement laissé dans l’installation avant de réessayer.

| Couche | Relevé et interprétation |
| --- | --- |
| Catalogue et signature | flatpak remotes --user --columns=name,url,options, flatpak remote-ls --user --columns=ref REMOTE et ostree remote gpg-list-keys sur le repo de la portée. Comparer les refs et l’empreinte approuvée. Un succès ici établit l’accès au catalogue. |
| Session utilisateur | Depuis la console, lancer les commandes du compte cible avec sa session normale. Relever id -u, loginctl session-status et la présence de DBUS_SESSION_BUS_ADDRESS. busctl --user status vérifie le bus de session. Une session créée par sudo ou un terminal non local peut avoir des variables et une identité différentes. |
| Répertoire d’exécution | stat -c '%u:%a:%F' -- "$XDG_RUNTIME_DIR" et test -S "$XDG_RUNTIME_DIR/bus". Vérifier que le dossier a le bon UID et un mode privé, généralement 0700 sous /run/user/UID. Un répertoire privé vide n’établit pas l’existence du bus ni des services activés. |
| Bus système et helper | busctl --system status doit joindre le bus système. Examiner systemctl status flatpak-system-helper.service puis journalctl -b -u flatpak-system-helper.service et les diagnostics polkit. Le helper est activé à la demande sur les versions qui le fournissent. Un échec de la portée --system sous utilisateur ordinaire peut venir de cette chaîne. Une installation utilisateur se diagnostique séparément. |
| Exécution et sandbox | Après une installation confirmée, utiliser flatpak -vv run --user ID puis répéter en --system. Vérifier bwrap --version, les dépendances installées, les AVC et journalctl du boot. Les problèmes de namespaces, de Bubblewrap ou de politiques se lisent lors de la création du sandbox. Un échec avant le lancement ne démontre pas à lui seul un problème de Bubblewrap. |
| Runtime et binaire | Comparer flatpak info --show-runtime ID, la ref runtime réellement installée, l’architecture x86_64 et le point d’entrée ex200-demo. Le runtime minimal et les binaires statiques sont propres à ce lab. Ils ne fournissent aucune pile applicative générique. Un ID visible ou un runtime présent ne vérifient pas le point d’entrée. |
| WSL | Comparer le PID 1, la présence du bus système, la session et les versions aux relevés RHEL. La présence d’un bus privé ou le message de permissions de WSLg n’identifie pas la socket exacte recherchée. |

Rejouer au besoin avec flatpak -vv install, et conserver stderr et le code retour. Si strace est disponible dans la VM de test, strace -f -e trace=connect -o "$trace" flatpak install … permet de corréler l’appel connect qui échoue avec la socket, l’étape et le journal concerné. Sur une VM protégée, continuer la recette sans trace si sa politique n’autorise pas ce diagnostic. Garder GPG, SELinux enforcing et les protections du sandbox pendant tous les essais. L’application CLI originale se valide sans interface graphique. [Référence Flatpak](https://docs.flatpak.org/en/latest/flatpak-command-reference.html)

## Matrice positive et négative

Pour les deux portées utilisateur et système, isoler l’autre portée par un état propre. Ajouter uniquement le remote de lab et sa clé contrôlée. Installer Inventory v1 et son runtime, relever ref, origine et commit, puis exécuter la commande et constater le témoin de version 1. Modifier l’URL du même remote vers v2. Exécuter update, vérifier un autre commit et la réponse v2, puis désinstaller le témoin et contrôler son absence dans la portée prévue. Consigner ce qu’affiche l’autre portée. Une recette indépendante laisse l’application cible déployée pour vérifier le lancement après un vrai reboot.

Pour chaque essai négatif, repartir d’un clone propre sans objet, clé ni runtime préexistant.

1. **Clé incorrecte.** Générer un deuxième bundle de lab et ajouter la clé publique de celui-ci au nouveau remote, tout en utilisant l’URL du premier bundle. Pendant l’actualisation ou l’installation, vérifier que les métadonnées ou commits signés par la première clé sont refusés. Conserver le code et l’erreur de signature. Un échec de connexion est un autre résultat.
2. **Remote non approuvé.** Publier sous une URL différente un catalogue de lab correctement signé. Laisser Flatpak interroger ce dépôt dans un snapshot séparé, puis lancer le validateur P08. Son assertion d’URL doit échouer même avec une clé valide. Rejouer aussi avec une autre clé approuvée par erreur dans le client mais différente de l’empreinte attendue par le scénario. L’assertion de provenance doit échouer.
3. **Runtime absent.** Importer la bonne clé dans un déploiement vierge. Pointer sur missing-runtime et vérifier l’erreur portant sur la ref de runtime, sans déploiement de l’application. Revenir au bundle complet, puis confirmer installation et lancement.
