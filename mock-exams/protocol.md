# Protocole commun des examens blancs

## Rôles et modes

| Rôle | Préparation et accès |
| --- | --- |
| Préparateur | Configure les VM isolées, publie les dépendances signées, vérifie le snapshot et relève l’état initial. |
| Candidat | Reçoit un seul énoncé, sa topologie, ses fixtures et la documentation locale. Travaille manuellement. |
| Correcteur | Utilise la copie approuvée. Observe depuis la cible et les pairs, conserve les résultats hors de la VM et dispose d’une console indépendante. |
| Corrigés | Restent accessibles à la révision après la remise, avec les liens vers les projets d’origine. |

En mode apprentissage, le chronomètre est facultatif. Remettre les indices séparément et utiliser `--task D05` lors de la notation pour observer une tâche de domaine. Les autres critères restent non évalués. En mode examen, appliquer la durée du registre, laisser seulement la documentation système locale et interdire Internet, IA, notes personnelles et corrigés. Le candidat travaille manuellement. La machine personnelle ne fait l’objet d’aucune surveillance. Le redémarrage de contrôle se déroule après remise. Le candidat n’intervient plus avant la mesure. Seuls les gestes GRUB demandés explicitement se déroulent au chronomètre.

## Installer et qualifier

1. Installer le commit approuvé sous `/usr/local/libexec/ex200/course` conformément à la [procédure de confiance](../docs/trusted-lab-code.md). Une personne qui possède root sur sa VM peut altérer son état et ses preuves. Exporter le relevé externe dès la collecte. Le correcteur traite les preuves comme des données JSON et exécute les scripts candidats sous le compte ordinaire exam-candidate.
2. Sur les trois rôles, attester adresse, MAC, interface, UUID DMI et snapshot via la console. L’environnement d’examen utilise le seul réseau interne `rhcsa-exam`, avec IPv4 10.200.20.0/24 et IPv6 fd52:4853:4100:20::/64. Le mode formation conserve server01 sur `rhcsa-lab`, en 10.200.10.0/24 et fd52:4853:4100:10::/64. Le pair de test est server02. Infra01 fournit DNS, temps, dépôt, backend et export selon la séance. Vérifier la déconnexion des autres adaptateurs au niveau hyperviseur et l’absence de route extérieure dans chaque invité.
3. Partir du [contexte exemple](context.example.json). Les valeurs nulles et les snapshots non attestés font échouer le contrôle. Créer un lab et un identifiant de tentative uniques, noter la version de sujet et la graine. Sur la cible et les pairs, installer le même contexte privé `root:root 0600` par chemin absolu. Les UUID et MAC sont ceux de la VM dans le profil choisi. Noter les empreintes des seules clés publiques approuvées.
4. Si le sujet utilise le stockage, qualifier exam01 et ses deux VDI SATA de 8 Gio indépendamment de server01. Suivre la [recette stockage](../docs/storage-qualification.md) pour l’inventaire et la restauration. Dans une copie privée de l’inventaire, mettre `role` à exam01, renseigner l’UUID du snapshot VirtualBox dans `snapshot.uuid`, ses deux UUID de médias dans `snapshot.media_uuids` et positionner `restore_tested` après restauration testée. Sur les pairs, conserver les mêmes métadonnées privées pour associer leurs résultats à la tentative. Vérifier les ports 1 et 2, l’OS sur un autre disque, les identifiants persistants, la capacité et l’état initial avant toute écriture. Un changement de configuration des VDI est hors de portée des scripts d’examen.
5. Sur un poste contraint, installer et qualifier un invité à la fois avec la mémoire minimale documentée pour l’installateur. Arrêter les autres VM. Rejouer ensuite les scénarios à vrais pairs quand la mémoire disponible suffit aux trois invités et que l’hôte conserve une marge. Sans cela, conserver les observations de pair et de persistance en NOT_TESTED.

## Prévol et remise

Depuis la console, choisir un dossier exam-NN absolu dans la copie approuvée et un chemin privé de contexte. Lancer les wrappers sous l’environnement nettoyé de la procédure de confiance.

~~~bash
run_exam() {
    sudo /usr/bin/env -i PATH=/usr/sbin:/usr/bin:/sbin:/bin LC_ALL=C \
        /usr/bin/bash "$exam_dir/scripts/$1.sh" "$context" "${@:2}"
}
run_exam preflight
run_exam setup
run_exam setup --apply
run_exam baseline
~~~

`setup --apply` dépose seulement les données de travail distinctes de la tentative. Il refuse un dossier de travail existant. Achever l’état initial contrôlé propre au sujet sur les rôles prévus. La baseline affiche le contexte, le boot et les critères déjà satisfaits. Le contrôleur valide les préconditions nécessaires et examine chaque résultat final déjà satisfait avant la remise. Un état partiel demande une restauration, suivie du prévol.

## Mesurer et attribuer les points

Conserver le premier boot et le rapport avant reboot avant toute reprise. Depuis chacun des pairs, `peer-ready.sh CONTEXTE --role server02` ou `--role infra01` fournit son identité. Ajouter `--target-boot BOOT_EXAM01` pour relever automatiquement dans les deux familles disponibilité SSH et filtrage source du sujet. Sur server02, les critères d’authentification demandent aussi `--ssh-keys KNOWN_HOSTS EMPREINTE CLE_APPROUVEE CLE_TEMOIN`. Les fichiers sont à la disposition du compte ordinaire exam-candidate en 0600 et l’empreinte est obtenue par la console. Le pair vérifie la bannière, lie la connexion à l’adresse isolée et refuse le repli mot de passe. Un filtrage attendu n’est recevable qu’avec le succès complémentaire du pair autorisé, le test local du service et l’examen de la politique effective.

Pour les autres critères de pair, relever le résultat commandé par l’énoncé, la source, la date et le boot directement depuis le rôle désigné. Examiner successivement les règles runtime et permanentes, la route source, l’authentification et les témoins d’application. Le correcteur rassemble hors VM les lignes JSON des pairs et ses observations manuelles. Le fichier privé comprend `binding` copié de la baseline, `target_boot` du relevé et `items`. Chaque ligne contient `criterion`, `role`, `observed_dmi`, `observed_boot`, `observed_at` en secondes Unix, `status` (PASS, FAIL, INFRA_ERROR ou NOT_TESTED) et `observation` factuelle. Les entrées sont autorisées pour les rôles du barème. Conserver les détails de provenance et les preuves brutes en dehors du dépôt.

Gestes observés en cours de tentative. Consigner le prompt ou l’événement exact, le rôle et la fenêtre avant changement, puis l’état final et les témoins préservés. Utiliser le relevé du correcteur sous le boot de remise pour les gestes qui ont nécessité un boot intermédiaire et conserver les boot IDs de ces gestes dans les preuves externes. Le CDN reste une séance distincte, sur la seule VM autorisée par la souscription, hors `rhcsa-exam` et hors chronomètre. L’observateur vérifie le RPM, la version et la provenance, puis reporte le résultat sous le critère CDN de la tentative. En l’absence de souscription, le critère reste non évalué.

~~~bash
run_exam grade --receipts "$first_receipts" --output "$first_dir"
# Redémarrer réellement depuis la console. Relever le nouveau boot et rejouer les pairs.
run_exam grade-after-reboot --prior "$first_dir/result.json" \
    --receipts "$final_receipts" --output "$final_dir"
~~~

Chaque appel écrit Markdown, CSV et JSON dans un dossier absolu neuf. Sans `--output` il imprime le JSON. Les répertoires sont destinés au correcteur et ne doivent pas être placés dans un parent contrôlé par l’apprenant. Copier immédiatement les trois résultats vers le stockage externe. Une preuve absente, d’un autre scénario ou d’un même boot laisse les points correspondants en attente. En cas de panne d’infrastructure durant la collecte, garder les états intermédiaires et reprendre sur le même état attesté. En cas d’intervention sur la configuration après remise, recommencer la qualification sur une tentative distincte. L’intervalle de score indique la plage possible sur 300. Comparer à l’objectif personnel 270 seulement quand le score est complet.

Après collecte, `reset.sh CONTEXTE` affiche les références de snapshot. Arrêter les VM, restaurer depuis l’hyperviseur, refaire le prévol. Les journaux, clés privées, inventaires et résultats restent hors Git.
