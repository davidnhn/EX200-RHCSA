# Point de santé de relève

## P12-C01

30 minutes, instance challenge, port 18083. Les deux unités du lab sont chargées, mais la configuration de l’instance peut avoir dérivé. Le service doit redevenir accessible à server02, garder son identité non privilégiée et revenir au prochain boot. Créer une surcharge d’instance bornée ajustant RestartSec à cinq secondes. Montrer la définition fusionnée et la valeur effective. Provoquer un échec du seul processus principal de cette instance et prouver son redémarrage automatique, puis vérifier l’arrêt normal et la reprise après reboot.
