# Déployer le contrôle de santé

## P12-G01

Sur server01 identifié avec snapshot, installer scripts/service.py en root, mode 0644, à /usr/local/libexec/ex200-p12.py. Si le nom est libre, créer le compte dédié avec `sudo useradd --system --user-group --no-create-home --shell /sbin/nologin ex200p12`. Vérifier son UID non nul, son groupe et son shell. Si le nom sert déjà à un autre usage, repartir d’un snapshot propre. Installer les deux modèles de configs dans /etc/systemd/system en root:root, mode 0644. Rétablir les contextes avec restorecon -v sur ces trois fichiers. Consulter systemd-analyze verify sur les deux unités après copie. La cible dépend de l’interface interne portant 10.200.10.11. Ouvrir 18081/tcp dans la seule zone interne confirmée, au runtime et de manière persistante avec firewalld. Relever l’état avant changement.

```bash
unit=ex200-p12-http@guided.service
# Recharger les définitions puis demander un démarrage ponctuel.
sudo systemctl daemon-reload
sudo systemctl start "$unit"
systemctl status --no-pager "$unit" ex200-p12-ready@guided.service
systemctl show -p Result -p MainPID -p ActiveState "$unit"
# Créer le lien de persistance et observer le résultat.
sudo systemctl enable "$unit"
systemctl is-enabled "$unit"
```

Dans la console de server02, lancer la sonde avec son UUID et mesurer une réponse HTTP 200 au port 18081. Arrêter le seul unit de l’exercice et rejouer les validations avec --stopped sur les deux rôles avant de le démarrer. Après reboot de server01, vérifier le serveur sans start et reprendre aussi une sonde depuis le pair. Le journal de server01 doit expliquer au moins un démarrage et un arrêt.

### Les modèles

Le Description en section Unit contient %i, l’instance. Wants et After rapprochent le démarrage de l’état réseau en ligne. Requires et After lient le service de préparation et le démon. En section Service, Type=oneshot attend la création du témoin, RuntimeDirectory le place sous /run avec un propriétaire géré, RuntimeDirectoryMode le rend traversable par le service, ExecStart lance Python avec l’instance et RemainAfterExit garde le répertoire tant que l’unité reste active. Type=exec attend un exec réussi, Environment rend la journalisation Python immédiate et Restart=on-failure réessaie les échecs après RestartSec. User et Group s’appliquent aux deux unités. NoNewPrivileges, ProtectSystem et ProtectHome limitent les privilèges, écritures et accès du démon. StandardOutput et StandardError journalisent. La section Install du service HTTP utilise WantedBy=multi-user.target. L’oneshot sans Install est appelé par dépendance.
