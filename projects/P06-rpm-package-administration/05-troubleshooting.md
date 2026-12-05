# Incidents P06

## P06-I01

Le marqueur, le fichier de configuration et la documentation appartiennent au même paquet. Une vérification signale un changement uniquement dans les données de configuration. Identifier les colonnes qui divergent, leur nature et la différence entre correction de mode ou de contenu.

## P06-I02

L’agent manque sur une machine réinstallée. Son fichier RPM existe, mais la transaction refuse une dépendance liée à la version du composant commun. Relever la version du candidat, la version installée et ce que le RPM déclare réellement. Démontrer que l’erreur est détectée avec le dépôt incomplet et aucun cache des autres dépôts.
