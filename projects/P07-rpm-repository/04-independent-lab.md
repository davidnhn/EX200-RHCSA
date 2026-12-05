# Autonome P07 · Dépôts HTTP d’agence

## P07-E01

Jeu **bravo**, durée indicative 45 minutes. Partir d’un client sans dépôt EX200 ni paquets bravo en base. Les candidats 1.0 et 2.0 sont exposés par `infra01`. Livrer les deux dépôts `ex200-base` et `ex200-updates` dans `/etc/yum.repos.d/ex200-rpm.repo`. Le premier pointe sur `http://10.200.10.10/lab/rpm/base`, le second sur `http://10.200.10.10/lab/rpm/updates`. Exiger les deux niveaux de signature et la clé approuvée déposée à `/etc/pki/rpm-gpg/RPM-GPG-KEY-ex200`. Les deux fichiers sont détenus par root, lisibles en 0644.

Prouver une installation 1.0 depuis le premier dépôt, puis une mise à jour 2.0 depuis le second avec son composant commun. Montrer les résultats à partir d’un cache vierge et les lignes d’historique pertinentes. Le résultat doit persister.

[Indices facultatifs](hints.md)
