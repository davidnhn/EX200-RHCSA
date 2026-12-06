# Correction P12

Reprendre le guidé avec autonomous ou challenge et le port correspondant. Vérifier les contextes restaurés puis appeler daemon-reload avant start. Avec Requires et After, le fichier ready est créé par l’oneshot avant l’ouverture du socket. Le mode de la zone firewalld doit borner le port à l’interface de lab. Le contrôle avec --stopped exige la disparition de la réponse depuis les deux rôles.

Pour challenge, systemctl edit ex200-p12-http@challenge.service avec la section Service et RestartSec=5s. Vérifier systemctl cat puis systemctl show -p RestartUSec et effectuer un vrai restart. Avant l’arrêt, le pair doit recevoir EX200 challenge user=ex200p12. Après le reboot, vérifier à nouveau sans démarrer le service à la main.

P12-I01. Le code 203/EXEC signale notamment un exec impossible. La mauvaise surcharge peut remplacer le chemin ou empêcher l’accès. Corriger l’ExecStart de cette instance, vider la valeur précédente dans le drop-in si nécessaire, vérifier puis relancer. P12-I02. Comparer les unités chargées, exécuter daemon-reload, puis rechercher un témoin absent ou illisible. Corriger le chemin et la dépendance ou restaurer le contexte avec restorecon. En cas de filtrage, corriger la règle du seul port dans la seule zone interne. Prévenir ces dérives par verify, revue de la définition fusionnée et contrôle pair.
