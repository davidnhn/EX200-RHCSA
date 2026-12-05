# Challenge P05 · Livraison logicielle

## P05-C01

Temps conseillé **25 minutes** sur un snapshot propre avec les trois comptes de l’autonome P04. Suivre la [matrice d’accès](fixtures/access-challenge.tsv). Créer `/srv/rhcsa-releases` en root:root et mode 0755. Dans `qa`, root:rhcsa-ops en mode 2770, livrer `rc notes.txt` non vide en rhcsa-analyst:rhcsa-ops et 0660. Le répertoire `outbox` a le même groupe et protège les entrées contre la suppression par l’autre membre.

Toute nouvelle session des deux membres crée désormais, par défaut sous `qa`, des fichiers 0640 et des sous-répertoires 2750. Le fichier livré garde un droit d’écriture du groupe. Démontrer que l’intervenant ne peut pas accéder au contenu, qu’un membre peut supprimer son propre objet de dépôt et que l’autre ne le peut pas. Refaire le constat après reboot.

[Indices facultatifs](hints.md)
