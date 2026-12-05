# Explorer le paquet d’agent

## P06-G01

Sur `server01`, partir d’un snapshot et d’un bundle RPM dont le manifeste et l’empreinte ont été validés. Sur la VM uniquement, importer la clé pédagogique déjà approuvée dans la base RPM et revoir le plan d’installation. Le composant commun et l’agent alpha sont dans `packages/`. L’import de clé persiste dans la base RPM jusqu’à la restauration du snapshot.

```bash
# Le chemin est évalué par Bash. Les doubles guillemets le gardent indivisible.
agent="$bundle/packages/ex200-alpha-agent-1.0-1.noarch.rpm"
common="$bundle/packages/ex200-alpha-common-1.0-1.noarch.rpm"
# -p lit l'en-tête du fichier, -R révèle la contrainte du composant commun.
rpm -qpi "$agent"
rpm -qpR "$agent"
sudo rpmkeys --import "$bundle/public.asc"
rpmkeys --checksig --verbose "$agent" "$common"
# Exclure les autres dépôts et exiger la signature des fichiers locaux.
# Les deux fichiers fournissent la dépendance.
sudo dnf --disablerepo='*' --setopt=localpkg_gpgcheck=1 install "$common" "$agent"
rpm -q ex200-alpha-agent
rpm -qf -- /usr/share/ex200/ex200-alpha-agent/status
rpm -ql ex200-alpha-agent
rpm -qc ex200-alpha-agent
rpm -qd ex200-alpha-agent
rpm -V ex200-alpha-agent
```

L’agent et le commun doivent être présents en 1.0. Les requêtes relisent le propriétaire par nom de fichier ou les catégories de fichiers depuis la base RPM. Vérifier que `rpm -V` ne produit aucun écart. Rendre ensuite l’ancien paquet alpha absent après avoir observé une installation témoin et un retrait. Un retrait modifie la base et peut supprimer des fichiers installés. Vérifier que le plan DNF se limite au témoin.

Sur un snapshot, modifier le fichier de configuration de test, observer les colonnes d’écart, puis rétablir une configuration nominale et contrôler de nouveau. Relever la transaction via `dnf history`. [Référence](02-command-reference.md)
