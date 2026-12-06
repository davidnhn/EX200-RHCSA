# Incidents Apache

## P24-I01

L’écoute échoue malgré une règle firewalld correcte. Lire le journal et l’AVC du lancement, vérifier ss, le port et son type. Une adresse d’écoute non présente produit un autre diagnostic.

## P24-I02

La page statique fonctionne mais le chemin de relais répond en erreur. Le backend peut être inaccessible ou le domaine peut refuser la connexion. Tester la source depuis l’invité identifié, comparer la politique, les journaux et la valeur effective du booléen.
