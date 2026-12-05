# Quatre représentations d’un paquet RPM

Un RPM contient un en-tête avec identité, dépendances, inventaire de fichiers, modes, attributs et scripts éventuels, puis une charge utile compressée. La signature peut être contrôlée avant installation. Un paquet de notre lab contient uniquement des fichiers de données et n’exécute aucun scriptlet. Les paquets d’exploitation peuvent exécuter des scripts lors d’une transaction. Examiner leur source et les conséquences de la transaction avant d’accepter.

**NEVRA** désigne Name, Epoch, Version, Release et Architecture. RPM compare des segments d’EVR avec ses propres règles, en commençant par l’epoch. Un tri alphabétique confond par exemple 1.9 et 1.10. Le paquet `ex200-alpha-agent` dépend précisément d’un composant `common` de même version. Une mise à jour de l’un peut donc imposer une transaction pour l’autre.

```mermaid
flowchart LR
    A["RPM signé : en-tête et charge utile"] --> B["Librairie RPM : contrôles et transaction"]
    C["DNF : candidats, dépôts et résolution"] --> B
    B --> D["Fichiers installés"]
    B --> E["rpmdb : métadonnées et fichiers attendus"]
    C --> F["Historique DNF"]
```

Le moteur RPM applique la transaction et enregistre ce qui devrait être installé. DNF sélectionne les fournisseurs de dépendances, construit un plan et délègue l’opération à RPM. Une interrogation de la base RPM prouve l’identité locale, sans prouver l’origine de la transaction. L’historique DNF donne le contexte de transaction, tandis qu’un dépôt présente des candidats éventuellement non installés.

`rpm -V` compare les fichiers installés aux métadonnées de la base. Pour un fichier de configuration marqué `%config(noreplace)`, une modification locale est parfois volontaire. Un déploiement de nouvelle version peut écrire un `.rpmnew` et conserver le contenu local. Analyser l’écart avant de réinstaller ou fusionner. La base et le contenu installé sont persistants. Le cache DNF est une optimisation, écartée pour les preuves hors ligne.
