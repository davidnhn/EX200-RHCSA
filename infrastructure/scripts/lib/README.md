# Bibliothèque Bash du laboratoire

Les fonctions ci-dessous sont chargées depuis le dépôt. Les valeurs d’identité et de résultat servent à établir les préconditions de recette. Les codes communs sont 0 succès, 1 échec d’assertion, 2 usage, 3 garde et 4 contrôle partiel.

| Fonction | Paramètres et retour | Effet |
| --- | --- | --- |
| `lab_log`, `lab_usage` | Niveau et message, ou message d’usage | Journalise sur stderr. Un usage incorrect vaut 2. |
| `lab_report_start`, `lab_expect`, `lab_not_tested`, `lab_report_end` | Identifiant stable puis libellé et commande pour une assertion | Comptabilise séparément PASS, FAIL et NOT_TESTED. Le bilan renvoie 1 si un test échoue, 4 si seul un contrôle manque. |
| `lab_workspace_root`, `lab_workspace_path` | Mode de lecture ou création, nom simple | Détermine le périmètre sous `$HOME/.local/share/ex200/workspaces` ou un parent explicite déjà possédé par l’utilisateur, via `RHCSA_WORKSPACE_PARENT`. Refuse root, chemins redirigés et noms avec des séparateurs. |
| `lab_create_workspace`, `lab_open_workspace` | Chemin du projet, nom et, à la création, jeu | Réserve un dossier utilisateur 0700 neuf, copie seulement la fixture et enregistre le jeu dans une marque 0600. À l’ouverture, vérifie projet, propriétaire et marque. |
| `lab_plain_path`, `lab_regular_artifact`, `lab_compare_artifact` | Workspace et chemin relatif, plus fichier attendu pour la comparaison | Refuse les liens dans les chemins d’objets consultés et contrôle l’ouverture du fichier selon le cas. Un lien évalué par P01 est traité explicitement. Les scripts sont destinés à un workspace local de lab, contrôlé par son apprenant. |
| `lab_scenario` | Nom du jeu | Admet guided, autonomous et challenge. |
| `lab_identity_matches`, `lab_require_target` | Observations OS/DMI/marque puis identité attendue, ou lab, rôle et UUID DMI | Vérifie root, RHEL 10, VirtualBox et la marque locale root 0600 avant toute action privilégiée. |
| `lab_read_public_identity` | Aucun | Rend les identifiants de lab à partir du fichier root 0644 et refuse les liens. Root construit cette projection lors de la recette. |
| `lab_require_isolated_interface` | Interface, MAC, IPv4/CIDR et IPv6/CIDR | Inspecte les adresses globales, noms de cartes, MAC, routage par règles et tables et transfert IP via des lectures. Compléter côté hôte avec `provision.py --audit-isolation training`. |
| `lab_disk_set` | Rôle et inventaire à triplets BY_ID, octets, ID_PATH | Requiert deux disques de 8 Gio sur server01 et exam01, aucun sur les deux autres rôles. Refuse les doublons textuels, udev ou canoniques avant lecture de leur état. |
| `lab_blank_disk_matches`, `lab_require_blank_disk` | Observations de taille, type, arbre, ID_PATH, signatures et ascendance de la racine, ou triplet inventorié | Contrôles conservateurs en lecture de disques vierges. La garde ne constitue pas une qualification destructive. |
| `lab_record_valid`, `lab_boot_records_match` | Preuve TSV ou preuves avant/après, boot courant et rôle | Compare lab, rôle, UUID DMI et boot IDs. |
| `lab_require_new_boot`, `lab_evidence_identity_matches` | Preuves capturées ou comparaison avec les arguments du validateur | Lit le boot ID courant et la marque publique. Refuse les preuves étrangères ou un boot non renouvelé. |

La [recette P00](../../../docs/qualification-rhel10.md) décrit les observations complémentaires du côté hyperviseur et de la console. L’audit invité n’atteste ni de l’isolement de l’hyperviseur à lui seul, ni du comportement d’une VM après restauration. Les contrôles de stockage restent en lecture seule jusqu’à leur qualification dans les invités.
