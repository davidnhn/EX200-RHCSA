# Incidents NFS et autofs

## P20-I01

L’export est présent, mais l’écriture est refusée au compte attendu. Comparer les UID/GID numériques des deux VM, le propriétaire du dossier probe et les AVC. Comparer aussi l’export effectif et l’adresse du client visible du serveur.

## P20-I02

Le démon tourne mais ne déclenche pas l’export attendu, ou le montage n’expire jamais. Identifier la clé, la carte chargée, les montages préexistants et les usages encore ouverts ou dont le répertoire courant est sous le point de montage.
