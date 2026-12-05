# Challenge P10 · Passation complète

## P10-C01

Temps conseillé **35 minutes**, jeu `challenge`. Écrire `deliver/audit.sh` pour l’équipe Web. Comparer les résultats quand l’occupation arrive à la limite du seuil, puis quand un maillon échoue.

Le script accepte deux arguments : un profil TSV d’une ligne (compte, unité, paquet, seuil d’occupation et chemin de référence), puis un répertoire de données contenant `audit.conf`, `events.log` et `peer.txt`. Employer les commandes `getent passwd NOM`, `id -u NOM`, `systemctl is-active UNITÉ`, `df --output=pcent CHEMIN` et une requête RPM avec format explicite, sans chemins absolus pour ces exécutables afin que le test puisse les substituer. Le dossier contient le seul fichier de configuration à vérifier (mode 0640, ligne entière `enabled=yes`), le journal synthétique format `NIVEAU|MESSAGE` et le témoin distant (`ok` ou `unavailable`).

Livrer sur stdout huit lignes TSV, dans cet ordre : `account` et NOM:UID, `service` et UNITÉ:ÉTAT, `disk` et CHEMIN:N%, `package` et NOM:VERSION-RELEASE.ARCH, `mode` et mode octal sans zéro initial, `config` et enabled ou disabled, `journal` et nombre d’événements ERROR, `peer` et valeur du témoin. Le code est 0 si conforme, 1 pour dérive observée (service inactif/failed, disque au-dessus du seuil, mode ou configuration incorrects, pair indisponible), 2 avec stdout vide et stderr commençant par ENV pour données ou commandes inexploitables. Un résultat `systemctl` de code 3 avec texte inactive ou failed est une dérive. Un code 4 se traite comme une observation indisponible. Une occupation égale au seuil reste conforme.

Sur les deux VM qualifiées, joindre au rapport une preuve manuelle de recherche et lecture du catalogue (P01–P02), l’archive et son transfert intègre (P03), le compte et l’accès correctement borné (P04–P05), la version et la provenance du paquet ou de l’application de lab (P06–P08), et le code et la fraîcheur du rapport (P09–P10). Après reboot, rejouer les contrôles persistants des déploiements, groupes et accès. Les contrôles automatisés de P10 vérifient la logique du rapport avec des doubles, tandis que le jury observe cette combinaison réelle.

[Indices facultatifs](hints.md)
