# Correction P06

Après prévol, choisir `v=bravo` pour l’autonome ou `v=charlie` pour le challenge. Dans une installation initiale, fournir les deux fichiers 1.0 comme dans le guidé. Le challenge les a déjà en base.

```bash
v=bravo
agent="ex200-$v-agent"
common="ex200-$v-common"
# -qR lit les besoins du paquet installé. -qpR lit ceux du futur fichier.
rpm -qR "$agent"
rpm -qpR "$bundle/packages/$agent-2.0-1.noarch.rpm"
# Les deux RPM signés appartiennent à une transaction qui résout l'EVR exact.
sudo dnf --disablerepo='*' --setopt=localpkg_gpgcheck=1 install "$bundle/packages/$common-2.0-1.noarch.rpm" \
    "$bundle/packages/$agent-2.0-1.noarch.rpm"
sudo dnf remove "ex200-$v-obsolete"
rpm -q --queryformat '%{NAME}|%{EPOCHNUM}|%{VERSION}|%{RELEASE}|%{ARCH}\n' "$agent" "$common"
rpm -V "$agent" "$common"
dnf history list
```

Le retrait vise uniquement le témoin. Accepter le plan après revue. `--queryformat` précise les cinq champs, et `\n` demande à RPM une ligne par paquet. `-V` doit être silencieux une fois la configuration nominale rétablie. En présence d’un `.rpmnew`, identifier et sauvegarder le contenu historique avant de rétablir exactement le contenu du scénario. Comparer `rpm -qc "$agent"` et `rpm -qf` sur le fichier corrigé.

P06-I01. Croiser la colonne d’intégrité avec `stat` et comparer la valeur attendue au contenu du RPM approuvé. Réinstaller seulement si le plan et la politique sur les configs sont connus. P06-I02. Utiliser `rpm -qpR` pour identifier l’EVR du commun, puis fournir cette version via le dépôt complet ou les deux fichiers signés. La résolution négative sur le dépôt incomplet confirme la cause. Consigner ce qui a changé dans l’historique.
