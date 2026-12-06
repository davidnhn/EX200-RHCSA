# Incidents réseau

## P21-I01

Le profil enregistré paraît correct et pourtant le pair IPv6 ne voit aucun service. Comparer UUID actif, adresses, voisinage, route et sockets. Une adresse link-local peut fonctionner sur un lien alors que le préfixe global est incorrect.

## P21-I02

getent renvoie le bon nom mais dig ne le résout pas. Comparer la requête directe sur chaque transport, les sources NSS et la ligne locale éventuelle. Distinguer une mauvaise zone d’un DNS indisponible.
