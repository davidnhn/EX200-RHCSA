# Incidents P08

## P08-I01

Le nom d’application semble absent. Reproduire sur une copie de travail le remappage vers un mauvais identifiant ou une confusion entre portées. Relever le catalogue et les déploiements par portée, et vérifier la branche et l’origine.

## P08-I02

L’application est visible mais la transaction d’installation signale un runtime indisponible. Sur une installation vierge, utiliser la vue `missing-runtime` prévue et la même clé approuvée, sans augmenter les permissions. Relever la référence runtime requise puis corriger le remote vers le dépôt complet. Vérifier aussi les signatures dans la vue restaurée.

Pour une erreur de connexion alors que le runtime est proposé, appliquer le [diagnostic de déploiement](tests/diagnostic-deployment.md) et relever l’étape exacte, le bus et la portée.
