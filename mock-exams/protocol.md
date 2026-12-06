# Protocole commun des examens blancs

## Rôles et moments de collecte

Le préparateur fournit les ressources du scénario et contrôle son état initial. Le candidat reçoit l’énoncé, la topologie, les données et la documentation locale. Le correcteur recueille des preuves sur la console du préparateur et les pairs. Les solutions restent séparées. En apprentissage, le chronomètre est facultatif et la correction peut cibler un domaine avec `--task D05`. En simulation, travailler manuellement avec la documentation locale, sans réseau extérieur, IA ni notes personnelles.

1. Préparer les trois rôles sur `rhcsa-exam`. Vérifier une seule carte interne par VM depuis VirtualBox et ses adresses IPv4 et IPv6 dans les invités. Conserver les preuves d’identité et snapshots. Utiliser une qualification propre à exam01 pour les deux VDI SATA de 8 Gio. [Qualification](../docs/qualification-rhel10.md) · [Stockage](../docs/storage-qualification.md)
2. Installer le commit approuvé sous `/usr/local/libexec/ex200/course`. L’administrateur enregistre le commit de 40 caractères dans `/usr/local/libexec/ex200/course.commit.json` sous la forme `{"commit":"…"}` avec mode 0600 et propriétaire root. Ce marqueur atteste la procédure d’installation et ne remplace pas le contrôle de l’archive. Préparer le [contexte privé](context.example.json) avec la version de `objectives.yaml`, la graine et les heures en secondes Unix. Une fenêtre de tentative englobe la préparation, les deux phases et l’éventuel atelier CDN. [Installation de confiance](../docs/trusted-lab-code.md)
3. Déterminer le rôle des pairs depuis leurs consoles. Sur server02 et infra01, `peer-ready.sh CONTEXTE --role ROLE` imprime l’identité, le boot et le contexte. Récupérer le boot de la cible avec `cat /proc/sys/kernel/random/boot_id`. Refaire le relevé pour chaque phase. Le même boot de pair peut rester valide entre deux phases si le pair reste allumé. Le boot cible doit changer.
4. Capturer la baseline avant la remise du dossier candidat. La commande refuse un témoin manquant, une dépendance indisponible ou un livrable déjà satisfait sans autorisation explicite dans le manifeste. Traiter les actions manuelles de départ et les préversions précisées dans l’état initial du scénario. Conserver la baseline validée hors VM en lecture seule. La restaurer dans le dossier privé du correcteur pour l’utilisation ci-dessous.

## Prévol et remise

Les commandes suivantes utilisent un shell de préparation en console. `exam_dir` est le chemin absolu du scénario dans la copie revue. `context` et `baseline_file` sont des chemins absolus privés. Les dossiers de résultat sont neufs et protégés. Le correcteur lit les fichiers de preuves comme JSON root:root 0600.

~~~bash
run_exam() {
    local action=$1
    shift
    sudo /usr/bin/env -i PATH=/usr/sbin:/usr/bin:/sbin:/bin LC_ALL=C /usr/bin/bash "$exam_dir/scripts/$action.sh" "$context" "$@"
}
run_exam preflight
run_exam setup
run_exam setup --apply
run_exam baseline --output "$baseline_file"
~~~

Setup écrit seulement les entrées de travail du scénario et refuse leur remplacement. Le préparateur complète manuellement le socle annoncé dans `starting-state.md`. Une baseline prête renvoie 0. Un état initial contenant des livrables non autorisés renvoie 4 avec les critères exacts. Restaurer le snapshot et rejouer le prévol dès qu’un prérequis est faux. Comparer les signatures RPM et OSTree au matériel approuvé avant d’ouvrir la séance.

Pour le stockage, faire observer A1 en ext4 sous le point de recette ou sous `/mnt/ex200-initial-keep`. La baseline consigne le SHA-256 du témoin réel, les identités des objets existants et fstab, puis le préparateur retire le seul montage temporaire s’il en a posé un. Le LV initial, quand le sujet le fournit, reste à 512 Mio avec son témoin vérifié. Dans EX03, recueillir le relevé indépendant après création du LV initial et avant extension. Avant chaque opération bloc, l’opérateur confirme le critère, la portée et l’état relatifs aux VDI qualifiés. `run_exam preflight --storage-criterion CRITERE --output CHEMIN` fournit un rapport en lecture seule. Une partition temporaire nécessite la recette isolée du sujet et un retour attesté au snapshot. Garder les références et les relevés hors VM.

## Correction et observations

Établir le [dossier de phase](phase.example.json) à partir des démarrages réellement constatés. Utiliser `before` depuis la remise jusqu’à la fin des observations initiales et enregistrer dans cette fenêtre les gestes du chronomètre. L’heure de début de `before` peut être l’ouverture du chronomètre, après la baseline, pour accueillir les observations transitoires. Le rapport est capturé à la remise. Préparer une fenêtre `after` distincte avec une date de début postérieure à la clôture de la première. Redémarrer réellement après remise et confirmer le nouveau boot avant toute intervention. Laisser une marge à la collecte, notamment pour l’expiration autofs. Les enveloppes contiennent le même contexte et les boots exacts. Les observations en cours de séance qui précèdent un reboot intermédiaire gardent leurs boots d’origine dans les pièces externes et sont attestées par l’évaluateur dans la phase de remise.

Depuis chacun des pairs, ajouter `--phase-session CHEMIN` à `peer-ready.sh`. Pour l’authentification SSH depuis server02, ajouter `--ssh-keys KNOWN_HOSTS EMPREINTE CLE_APPROUVEE CLE_TEMOIN`. Les fichiers sensibles restent en 0600 sous l’identité ordinaire du pair. Recueillir l’empreinte en console. Réunir les lignes de pair et les observations manuelles dans le [relevé exemple](receipts.example.json). Sur le poste du correcteur, comparer routes et politique effective du pare-feu, puis confronter le succès IPv4/IPv6 du pair prévu et le refus depuis l’autre rôle. Des adresses candidates divergentes sont évaluables localement. Les sondes actives demandent un profil isolé conforme.

Pour les transactions RPM D07.05, conserver les signatures des deux fichiers et l’identifiant d’historique avant chaque changement de version. Renseigner `details` avec `transaction_id` et `artifact_signatures` égal à `verified` seulement après lecture des sorties de vérification. La transaction locale et la mise à jour par dépôt sont deux observations. Pour EX03, joindre au critère d’agrandissement le relevé externe complet du prévol dans details.growth_checkpoint. Ce document porte l’identifiant du critère, la tentative, le boot, l’heure et le témoin calculé avant extension. Pour autofs, libérer les références au montage, relever l’état sans parcourir le répertoire, puis observer le premier accès, l’expiration et le deuxième accès. L’outil refait ce cycle au boot suivant avec un délai borné. Aucun remontage forcé pendant la recette.

~~~bash
run_exam grade --phase-session "$before_phase" --baseline "$baseline_file" --receipts "$first_receipts" --output "$first_dir"
# Redémarrer depuis la console, puis préparer les relevés du second boot.
run_exam grade-after-reboot --phase-session "$after_phase" --baseline "$baseline_file" --prior "$first_dir/result.json" --receipts "$final_receipts" --output "$final_dir"
~~~

Le rapport donne le budget et le résultat hors ligne puis le résultat CDN distinct. Le budget pédagogique global reste 300 avec le CDN. Garder le score global incomplet lorsque des points restent non évalués. Pour le CDN, qualifier la VM connectée séparément et utiliser `--cdn-receipt` avec le [relevé connecté](cdn.example.json). Comparer source, version et transaction du canal approuvé sans recopier les informations RHSM. Tant que l’atelier manque, utiliser le score hors ligne avec son propre dénominateur.

Les fichiers Markdown, CSV et JSON se composent des mêmes verdicts. Exporter les versions initiale et finale vers le stockage indépendant. Un participant root peut modifier l’état de l’invité, les outils et le système de fichiers de la VM. L’opérateur indépendant conserve les mesures de pair et les résultats dès leur collecte. Le moteur borne le test des scripts Bash par compte ordinaire, espace réseau séparé, interdiction d’élévation, 5 secondes par appel et taille de sortie. L’UID garde les accès à ses propres fichiers et processus. Les tests fonctionnels restent sur la VM éphémère. Après collecte, arrêter les VM et restaurer les snapshots proposés par `reset.sh`. Rejouer le prévol.
