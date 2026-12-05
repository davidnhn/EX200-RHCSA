# Challenge P07 · Reprendre le service Charlie

## P07-C01

Temps conseillé **30 minutes**. Partir d’un snapshot indépendant avec des entrées de dépôt absentes ou incorrectes. Livrer `ex200-base` sur `file:///srv/ex200-repo/rpm/base` et `ex200-updates` sur `http://10.200.10.10/lab/rpm/updates`. Les fichiers, modes, clé approuvée et politiques GPG sont identiques à ceux de l’autonome. Installer l’agent charlie et son commun en 1.0 par la source locale, puis atteindre 2.0 par la source HTTP. Prouver l’origine et le refus lorsque seule la source de mise à jour incomplète est disponible sur un installroot neuf.

[Indices facultatifs](hints.md)
