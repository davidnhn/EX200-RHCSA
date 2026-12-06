# Validation et preuves sur VM RHEL 10

## États de couverture

| État de registre | Critère |
| --- | --- |
| `planned` | Un objectif officiel est relié à un projet, à des scénarios, à des preuves attendues et à au moins un examen complet. |
| `partial` | Des artefacts existent, avec un périmètre restant identifié dans le rapport de lot. |
| `implemented` | Les sous-compétences disposent d’exercices et de solutions, de contrôles nominaux et négatifs, et d’un contrôle post-reboot lorsqu’il s’applique. Les tests statiques et unitaires concernés sont consignés. |
| `rhel10_verified` | Les contrôles applicables ont réussi sur RHEL 10 et un rapport permet de les rejouer. Il couvre cas négatifs, changement de boot et vérifications manuelles selon le scénario. |

Une couverture planifiée signifie que la compétence a une place dans le parcours. La matrice doit signaler toute compétence partielle et le [rapport de lot](../reports/lot-01.md) référence les preuves disponibles.

Chaque manifeste version 2 identifie le guidé, l’autonome, le challenge, les incidents, les assertions et les observations avec des identifiants stables. Il relie les tests positifs et négatifs à des cas exécutables. Une checklist de recette seule reste une observation. `persistent` commande la référence au script post-reboot. Les tests de fixture justifient l’implémentation du contrôle qu’ils exercent. Le statut `partial` rend visibles les validations de comportement encore manquantes.

Pour `rhel10_verified`, la section `evidence` contient plateforme RHEL, version 10.x, rôle de VM (`vm`), date `tested_at`, résultat `passed` et rapport sous `reports/`. Le rapport cite l’objectif et contient les lignes `PASS ID_ASSERTION` des contrôles exécutés. Le relevé `before` décrit `lab_id`, `role`, `dmi_uuid` et `boot_id`. Si l’objectif est persistant, fournir aussi `after` avec la même identité et un boot ID différent, ainsi que `after_reboot: passed`. Expurger la preuve de tout secret et consigner la corrélation localement. Le contrôle de dépôt vérifie les références et la cohérence de l’identité. La preuve d’exécution reste dans la recette réellement observée.

## Niveaux de preuve

| Niveau | Contexte | Exemples |
| --- | --- | --- |
| Statique | Poste de travail ou CI Linux | ShellCheck, shfmt, contrôle YAML, liens Markdown et cohérence des identifiants. |
| Unitaire | Processus isolé, fixtures ou commandes simulées | Bats, erreurs d’arguments, sorties de fonctions, garde-fous et droits insuffisants. |
| Intégration | Deux composants ou plus dans un environnement identifié | Fixtures de dépôt, collecte de rapport, scénario de service avec vrai client. Préciser le système utilisé. |
| VM RHEL 10 | VM avec le matériel virtuel et les services attendus | Disques, root, systemd, GRUB, SELinux, NetworkManager, firewalld et disponibilité depuis le pair. |
| Post-reboot | Même instance et boot distinct | Montages, swap, journaux précédent/courant, services, DNS, synchronisation et politiques persistantes. |
| Manuel | Présence requise au clavier ou à la console | Cible sélectionnée, récupération, arrêt complet, restauration snapshot, procédure interactive et comportement utilisateur. |

## Recette d’un scénario

1. Relever version RHEL, noyau, version VirtualBox, firmware, VM, profil réseau, snapshot initial et rôles de disques. Pour les preuves publiées, conserver des alias fictifs et une référence au snapshot.
2. Vérifier le prérequis, conserver les témoins utiles, puis exécuter `setup.sh` lorsque le projet en fournit un. Confirmer que le travail évalué reste à faire.
3. Réaliser les tâches manuellement. Exécuter le validateur et conserver les résultats par assertion. Comparer l’état courant, l’état déclaré, l’accessibilité depuis le pair et le comportement sous les identités cibles.
4. Depuis un état maîtrisé, introduire une configuration erronée bornée et vérifiable. Rejouer le test correspondant, vérifier son échec, corriger ou restaurer, puis rejouer le cas nominal.
5. Pour une tâche durable, capturer le triplet de lab et le boot ID avant et après le redémarrage normal. Vérifier les résultats sans réexécuter la préparation ni modifier les services évalués. Suivre la procédure ci-dessous.
6. Consigner ce qui requiert la console ou une observation manuelle. Restaurer l’état du lab après collecte et vérifier les témoins de restauration.

### Assertions attendues

- Services et pare-feu. Tester l’état annoncé, l’écoute prévue, une requête qui aboutit et la restriction attendue depuis un pair contrôlé.
- Stockage. Tester identité et taille de la source, type, options, état monté, lectures/écritures témoins et intégrité des données. Distinguer taille du LV et taille du système de fichiers.
- Identités. Exécuter les essais d’accès sous les identités concernées. Recréer une session après un changement de groupes. Appliquer le refus attendu comme assertion.
- SELinux. Relever le mode courant, l’état prévu au prochain boot, les contextes et règles persistantes, et la réponse du service en enforcing.
- Planification. Mesurer un déclenchement dans une fenêtre bornée à partir d’un marqueur du scénario. Vérifier cron, timer et tâche ponctuelle selon leurs règles propres.
- Journaux. Rechercher un événement repérable dans le boot où il a été émis. Consigner le nouveau boot et le résultat de la consultation de l’ancien.

### Capturer et comparer les démarrages

Depuis la console de l’invité qualifié, créer la preuve du premier démarrage avec la copie revue. `boot-proof.sh` compare le rôle, le lab et l’UUID du paramètre à la marque protégée et au DMI effectivement lu par root. La redirection est effectuée par le shell apprenant. Garder les fichiers dans un emplacement local privé.

```bash
sudo /usr/bin/env -i PATH=/usr/sbin:/usr/bin:/sbin:/bin LC_ALL=C /usr/bin/bash \
    /usr/local/libexec/ex200/course/infrastructure/scripts/boot-proof.sh "$lab_id" server01 "$dmi" >"$before_file"
```

Après redémarrage, utiliser la même commande vers `"$after_file"`. Depuis le dossier du projet, invoquer le script avec les deux lignes, citées pour conserver leurs tabulations, puis les arguments du validateur.

```bash
# Projet P01, P02 ou P03 : garder le compte apprenant.
bash scripts/validate-after-reboot.sh "$(<"$before_file")" "$(<"$after_file")" "$workspace_name"
# Projet P04 ou P05 : fournir l'identité de la même VM et le jeu à contrôler.
sudo bash scripts/validate-after-reboot.sh "$(<"$before_file")" "$(<"$after_file")" "$lab_id" "$dmi" autonomous
```

Pour P03, ajouter les arguments `--remote` du validateur pour observer le pair. Pour P00, ajouter le rôle avant le DMI, puis les paramètres d’interface, d’adresses et de disque. Les points d’entrée comparent le boot ID courant et la marque publique au tuple après. Un résultat d’une autre instance ou un redémarrage inchangé est refusé. Ce format lie les relevés. L’encadrant atteste leur collecte sur les consoles identifiées.

Pour P06, utiliser la même signature que pour P04 ou P05. Pour P07, ajouter l’empreinte publique du bundle RPM après le scénario. Pour P08, utiliser le compte apprenant sans `sudo` et fournir l’empreinte du bundle Flatpak. Reprendre le jeu exact avant et après le reboot et conserver une observation manuelle distincte pour les transactions et leur provenance. [Rapport du lot 3](../reports/lot-03.md)

Pour P11 à P16, les points d’entrée de recette détaillent les paramètres après les deux preuves. P12 ajoute le rôle entre le lab ID et le DMI. P13 relit le marqueur du boot avant. Pour P14, la console atteste le choix ponctuel et la récupération du compte fictif. P15 vérifie les nouvelles traces cron et timer dans une fenêtre bornée du boot courant. P16 attend l’acquisition avant la mesure. [Rapport du lot 4](../reports/lot-04.md)

Pour P17 à P19, donner à la recette l’inventaire privé de l’état approuvé. Vérifier les identités stables et corréler tout changement de major:minor après reboot. P17 vérifie la table, les UUID et les montages du mode choisi. P18 compare la capacité, la topologie et les témoins relus. P19 s’exécute avant toute activation manuelle de la swap ou des montages du jeu. P20 vérifie séparément le montage permanent et le premier déclenchement autofs. [Qualification et limites des contrôles de stockage](storage-qualification.md)

Pour P21 à P25, conserver séparément les résultats de la cible et des vrais pairs. Si seul server01 redémarre, corréler ses deux preuves et rejouer les sondes depuis les pairs après sa reprise. P22 teste les clés depuis les comptes ordinaires et garde les empreintes locales. P23/P24 comparent les contextes, le mode et les réponses après reboot. P25 lie la preuve du stockage à sa qualification et rend les observations manuelles explicites. [Copie protégée des validateurs root](trusted-lab-code.md)

### Format minimal du rapport

Pour EX01 à EX08, établir la baseline, les fenêtres de phase et les boots des trois rôles. Une cible exam01, les pairs transférés vers rhcsa-exam et les deux médias dédiés requièrent une recette distincte de la formation. Copier les preuves de pair et les rapports hors de la VM avant toute reprise. Pour les AVC, noter boot, fenêtre, chemin et inode. [Protocole d’examen](../mock-exams/protocol.md) · [Recette des booléens](../projects/P24-selinux-web-server/tests/boolean-recipe.md)

Pour chaque preuve, relever date, version ou commit du dépôt, lot, projet ou examen et identifiant d’objectif. Inclure contexte de VM, commandes ou gestes effectués, statut, code retour si pertinent, extrait anonymisé, limites et résultat du contre-test. Ajouter les identifiants de boot avant et après quand la preuve porte sur la persistance. Indiquer « non exécuté » avec le motif si le matériel ou la VM manque. Conserver les preuves brutes dans un emplacement local ignoré et publier les extraits relus.
