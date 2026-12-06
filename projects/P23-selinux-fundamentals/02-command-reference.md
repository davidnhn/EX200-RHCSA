# Modes, contextes et événements

| Besoin | Syntaxe et résultat |
| --- | --- |
| Mode effectif et déclaré | getenforce expose Enforcing, Permissive ou Disabled. sestatus décrit la politique et le mode de configuration. Lire aussi /proc/cmdline et la ligne SELINUX du fichier local. |
| Mode temporaire | sudo setenforce 0 active permissive pour la séance et sudo setenforce 1 revient à enforcing. Le passage est réservé à la VM isolée, sous console, avec retour programmé dans la commande d’essai et contrôle immédiat. |
| Types réels | ls -ldZ CHEMIN affiche le contexte d’un répertoire, ls -lZ celui d’un fichier. ps -eZ liste les processus avec leurs domaines. id -Z lit le contexte de la session. |
| Type prévu | matchpathcon CHEMIN lit le contexte de chemin. -V vérifie la concordance avec le contexte actuel. sudo restorecon -v CHEMIN l’applique, -R permet une arborescence strictement bornée. |
| Modifier l’attribut | sudo chcon -t TYPE FICHIER change le type réel. Réserver le mauvais type à un témoin dédié dans le snapshot. |
| Modifier la règle | sudo semanage fcontext -a -t httpd_sys_content_t '/srv/chemin(/.*)?' ajoute une règle. -m change une association locale existante et -d retire exactement la règle passée. Exécuter restorecon après la règle. |
| Lire un refus | sudo ausearch --start boot -m AVC,USER_AVC -i sélectionne les événements depuis ce boot et interprète les champs. Conserver l’ID et la fenêtre autour de la requête. sudo ausearch … --raw peut alimenter audit2why pour expliquer le refus. |

**EX200.** Modes, types et restauration de contextes. **Compléments.** Analyse détaillée des événements et portée des domaines. Relever les versions de policycoreutils, SELinux targeted et audit dans la VM.
