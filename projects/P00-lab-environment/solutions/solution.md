# Corrigé de mise en service

Pour l’autonome A, appliquer aux VM de soutien le profil décrit dans le [guidé](../03-guided-lab.md) avec les adresses de l’[inventaire](../../../infrastructure/inventories/lab.example.yaml). Relever le MAC et contrôler l’interface dans les deux sens depuis chaque console. Pour SSH, démarrer et activer `sshd`, autoriser le service dans la zone intérieure si elle le requiert, créer le compte dédié avec son répertoire personnel, puis relever l’empreinte de la clé hôte sur `server02`. Créer `inbox` sous ce compte en mode 0700. L’identité de l’apprenant s’authentifie avec une clé qu’il génère pour P03.

Pour B, préparer `exam01` avec les deux disques d’exercice libres. Arrêter les deux pairs, appliquer le profil VirtualBox d’examen, puis activer uniquement le profil invité de l’examen. Garder le segment de formation séparé. Contrôler les adresses et la résolution dans ce segment seulement. Créer le snapshot à froid puis vérifier sur un clone qu’un témoin créé après le snapshot disparaît lors d’une restauration et que le témoin précédant le snapshot reste présent.

Incident A. Si l’adaptateur est sur le bon segment mais la mauvaise configuration IP est active, confirmer le MAC et les préfixes avant d’activer le profil approprié depuis la console. Vérifier avec les deux familles et consigner le profil dans l’inventaire pour éviter une récidive.

Incident B. Réconcilier SATA, `lsblk` et `udevadm info`. Un ID_PATH différent du relevé est un motif d’arrêt. Corriger l’inventaire uniquement après identification concordante. En présence de signatures, conserver l’état et traiter le support comme déjà utilisé. Un support vierge distinct permet de rejouer le test.
