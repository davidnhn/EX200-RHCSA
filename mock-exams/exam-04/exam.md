# EX04 — Accès au portail d’atelier

Le portail d’atelier est réservé aux rôles sur un réseau interne. Établissez deux familles de connectivité et conservez les refus attendus.

**105 minutes · 300 points.** Exécuter manuellement sur la cible attribuée. [Topologie du candidat](topology.md)

Entrées /srv/ex200-exam-input/EX04, travaux /var/lib/ex200-work/EX04. Utiliser la documentation locale. Remettre le sujet avant le redémarrage de contrôle, sauf gestes de démarrage demandés pendant l’épreuve. Les observations intermédiaires sont relevées avec l’évaluateur. Les accès explicites depuis les pairs sont réalisés dans les VM assignées. Les résultats persistants doivent être observables sans réparation après reboot.

## EX04-T08 — Réseau

### EX04-C01 — Profil réseau persistant (24 pts)

Livrer le profil actif ex200-ex04 sur la seule carte inventoriée. Adresses 10.200.20.21/24 et fd52:4853:4100:20::21/64, configuration manuelle et autoconnect. Aucune passerelle ni route extérieure. Vérifier après reboot.

### EX04-C02 — Résolution du nom (23 pts)

Configurer le nom statique ex04.lab.test. Le DNS d’infra01, le résolveur configuré et NSS doivent renvoyer les adresses de l’examen. Aucune entrée locale ne doit masquer ce nom. Observer après reboot.

### EX04-C03 — Activation durable de SSH (23 pts)

Rendre sshd.service actif et activé au boot d’exam01.

### EX04-C04 — Disponibilité SSH du pair (23 pts)

Depuis server02, vérifier l’arrivée d’une bannière SSH d’exam01 sur IPv4 et IPv6, y compris au nouveau boot.

### EX04-C05 — Filtrage des deux sources (23 pts)

Le port SSH 22 d’exam01 accepte server02 et refuse infra01 en IPv4 et IPv6. Confronter les décisions à la route source, au vrai service et à la règle effective de firewalld. Rejouer après reboot.

## EX04-T10 — Sécurité

### EX04-C06 — Ouverture Web dédiée (23 pts)

Dans la zone ex200-ex04 de la seule carte interne, rendre le port TCP 18204 autorisé en runtime et permanent. Conserver le filtrage SSH du jeu s’il est évalué et préserver les autres zones.

### EX04-C07 — Masque de création (23 pts)

Dans une nouvelle session de connexion exam-candidate, le masque par défaut est 0027. Vérifier l’effet sur un nouveau fichier et un nouveau répertoire sans toucher aux modes existants.

### EX04-C08 — Accès SSH par clé (23 pts)

Depuis server02, atteindre exam-candidate avec la clé d’exercice approuvée et l’empreinte hôte vérifiée en console. Une autre clé doit être refusée sans repli vers le mot de passe, dans les deux familles.

### EX04-C09 — Enforcing et permissive (12 pts)

Observer le passage contrôlé au mode permissif et le retour immédiat à enforcing sur le snapshot autorisé. Le mode courant et la configuration pour le prochain boot doivent être enforcing.

### EX04-C10 — Identifier les types (23 pts)

Identifier le domaine httpd_t du véritable Apache et le type httpd_sys_content_t du fichier /srv/ex200-ex04-web/probe.txt. Conserver l’association au processus et au fichier du jeu.

### EX04-C11 — Restaurer le contexte de chemin (23 pts)

Rétablir le contexte httpd_sys_content_t attendu de /srv/ex200-ex04-web/probe.txt. La politique effective de chemin et le type réel doivent coïncider aussi après reboot.

### EX04-C12 — Port Apache confiné (23 pts)

Publier /probe.txt sur le port TCP 18204 d’exam01 avec le vrai Apache en enforcing. Associer localement ce port à http_port_t. La réponse attendue est « EX04 web » suivie d’un saut de ligne et doit survivre au reboot.

### EX04-C13 — Relais inverse restreint (23 pts)

Le chemin /relay/probe.txt du port 18204 doit relayer exclusivement le témoin « EX04 backend » d’infra01. Rendre persistant le booléen de relais ciblé. Garder la permission générale de connexion à off et /holdback.txt inaccessible (HTTP 403).

### EX04-C14 — Observer le mode permissif transitoire (11 pts)

En console sur la VM isolée et avec l’évaluateur, observer brièvement le mode permissif puis rétablir enforcing dans le même boot. Conserver les deux lectures avec leur heure et le boot ID. Achever les tests Web en enforcing.
