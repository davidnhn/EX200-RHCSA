# Autonome P05 · Passation d’exploitation

## P05-E01

Utiliser le jeu [access.tsv](fixtures/access.tsv) et des comptes issus de l’autonome P04. Depuis l’état restauré, créer `/srv/rhcsa-collab`, root:root, 0755. Le dossier `team` sous ce parent doit appartenir à root:rhcsa-ops, admettre la collaboration des deux membres et transmettre leur groupe aux nouveaux objets. Livrer `team/handover.txt` non vide, appartenant à rhcsa-analyst:rhcsa-ops en mode 0660.

Sous `drop`, accorder les mêmes droits au groupe et empêcher la suppression par un membre d’une entrée créée par l’autre. En nouvelle session, les créations ordinaires de chaque membre produisent un fichier 0660 et un répertoire 2770 sous `team`. L’intervenant ne peut ni lire ni écrire. Effectuer un contrôle de persistance après redémarrage. Durée indicative de 35 minutes.

[Indices facultatifs](hints.md)
