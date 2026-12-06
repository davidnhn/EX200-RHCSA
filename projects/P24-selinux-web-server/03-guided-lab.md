# Déployer un serveur de relève confiné

## P24-G01

Sur server01, infra01 et server02 qualifiées, garder le réseau interne, des snapshots dédiés et SELinux enforcing. Partir d’un instantané avant P22 (aucune zone DROP de l’exercice SSH réutilisée), ou autoriser le port Web seulement dans la politique de lab choisie pour cette séance. Sur infra01 préparer /var/www/html/ex200-p24-backend/guided/probe.txt, contenu EX200 P24 backend guided, en contexte de contenu normal. Constater une vraie réponse d’infra01 depuis server01 avant de configurer le proxy.

Sur server01, préparer les témoins probe.txt (EX200 P24 guided) et holdback.txt (contenu fictif distinct, mode 0644) sous /srv/ex200-p24-guided. Dans la vraie configuration Apache, importer le [modèle](configs/ex200-p24.conf.example). Listen attache les deux adresses internes au port dédié. Alias dirige la requête statique vers l’arbre. Options et AllowOverride évitent l’exécution CGI et des surcharges inattendues. ProxyRequests Off exclut le proxy direct. ProxyPass et ProxyPassReverse font relayer le chemin fixé vers le seul backend prévu. Confirmer proxy_module et proxy_http_module et vérifier httpd -t.

1. Confirmer que 18181 est libre dans ss et compatible avec la configuration SELinux observée. Le port est un choix de séance, jamais une autorisation d’écraser une association existante. Ouvrir seulement 18181/tcp dans la zone interne. Relever un échec attendu de liaison avec le type inadéquat et comparer à l’AVC name_bind.
2. Ajouter 18181/tcp à http_port_t dans la politique locale, puis relancer le service. Conserver les échecs de bind et de lecture comme deux diagnostics indépendants.
3. Définir /srv/ex200-p24-guided(/.*)? en httpd_sys_content_t et la règle plus spécifique de holdback.txt en default_t (ajouter cette dernière après la règle de base). Appliquer restorecon puis contrôler stat, ls -Z et matchpathcon -V. Enforcing reste actif. Confirmer HTTP 200 pour probe et 403 pour holdback depuis le pair.
4. Si le proxy est refusé avec AVC name_connect alors qu’infra01 répond, comparer les booléens concernés. Essayer seulement httpd_can_network_relay, puis rendre sa valeur durable quand l’effet réel est confirmé.

```bash
# Une fois le nom du booléen et la cause confirmés sur l'invité.
getsebool httpd_can_network_relay httpd_can_network_connect
sudo setsebool -P httpd_can_network_relay on
sudo systemctl enable httpd.service
sudo httpd -t
```

Vérifier en IPv4 et IPv6 le contenu, le relais et le refus. Après reboot, observer le domaine, la politique locale et les mêmes réponses. Revenir aux valeurs et fichiers du snapshot lorsqu’il est prévu de terminer la séance.
