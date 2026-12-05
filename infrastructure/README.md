# Infrastructure du laboratoire

L’[architecture](../docs/architecture.md) décrit le plan retenu. L’[inventaire d’exemple](inventories/lab.example.yaml) est un modèle de lecture. En P00, dériver un fichier `lab.local.yaml` ignoré par Git et y renseigner les identités réelles du lab avant toute mutation.

Le [provisionnement VirtualBox](virtualbox/README.md) crée les définitions et médias vierges. Le [projet P00](../projects/P00-lab-environment/README.md) détaille installation, contrôles et snapshots. Les [fonctions Bash de garde](scripts/lib/README.md) s’utilisent dans les VM identifiées. Les médias RHEL, artefacts de dépôt et preuves brutes restent sur le poste ou dans le lab.
