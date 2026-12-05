# Correction P07

Sur la cible approuvée, comparer les [contrats de jeu](../fixtures/autonomous.repo) et le [jeu challenge](../fixtures/challenge.repo). Reconstituer les sections et relever le mode de la configuration et de la clé avec `stat -c '%u:%a'`. Tester d’abord la configuration dans un environnement isolé afin que les autres dépôts et les clés déjà importées ne masquent aucun défaut.

```bash
agent=ex200-bravo-agent
# Chaque invocation n'a qu'une source. Les guillemets préservent les arguments.
sudo dnf --disablerepo='*' --enablerepo=ex200-base install "$agent"
sudo dnf --disablerepo='*' --enablerepo=ex200-updates upgrade "$agent"
rpm -q "$agent" ex200-bravo-common
# L'identifiant de transaction est choisi après avoir lu la liste.
dnf history list
dnf history info "$transaction_id"
```

Dans le challenge, reprendre les noms de charlie ainsi que les URL imposées. Le résultat défini est 2.0. Pour les preuves de résolution isolées, rejouer la [recette installroot](../../../infrastructure/repositories/rpm/rehearse.sh) avec la clé approuvée. `--refresh` et un installroot neuf ont des rôles différents : l’un actualise la lecture, l’autre écarte les métadonnées et paquets de l’état précédent.

P07-I01. Corriger l’URL par rapport à la racine réellement publiée, tester `repodata/repomd.xml`, puis reprendre la liste. P07-I02. Comparer l’empreinte au canal de confiance avant d’importer. Si l’empreinte et la signature conviennent, vérifier si le dépôt ne fournit que l’agent, sans le commun de même EVR. Revenir au dépôt complet et vérifier la résolution. Un succès sur un autre dépôt ou un cache préexistant ne constitue pas cette preuve.

Pour le CDN, identifier un paquet et sa version disponible depuis une souscription autorisée, vérifier le résultat de la transaction et capturer uniquement les champs de version, origine et résultat. Restaurer l’isolation du lab ensuite.
