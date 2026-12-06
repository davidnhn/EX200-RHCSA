# Incidents bloc et fichiers

## P17-I01

fdisk sur le média confirmé montre la nouvelle table, mais lsblk donne un ancien nombre d’entrées. Constater les holders et montages. Une relecture refusée peut indiquer qu’un enfant est encore utilisé.

## P17-I02

Une partition du type GPT attendu produit un montage incompatible, ou un témoin disparaît à l’ouverture du point de montage. Comparer les signatures, le type détecté et le chemin couvert par findmnt avant une action.
