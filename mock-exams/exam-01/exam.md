# EX01 — Dossier des habilitations d’un site d’archives

L’équipe transfère le registre du bureau Atlas. Vous devez livrer un dossier contrôlé aux responsables des archives.

**60 minutes · 300 points.** Exécuter manuellement sur la cible attribuée. [Topologie du candidat](topology.md)

Entrées /srv/ex200-exam-input/EX01, travaux /var/lib/ex200-work/EX01. Utiliser la documentation locale. Remettre le sujet avant le redémarrage de contrôle, sauf gestes de démarrage demandés pendant l’épreuve. Les observations intermédiaires sont relevées avec l’évaluateur. Les accès explicites depuis les pairs sont réalisés dans les VM assignées. Les résultats persistants doivent être observables sans réparation après reboot.

## EX01-T01 — Outils essentiels

### EX01-C01 — Trace de session (16 pts)

Dans /var/lib/ex200-work/EX01, créer shell.txt contenant une seule ligne « EX01 session ». Le fichier se termine par un saut de ligne.

### EX01-C02 — Capturer un flux (16 pts)

Enregistrer la sortie standard correspondant au contenu intégral de /srv/ex200-exam-input/EX01/source.txt dans /var/lib/ex200-work/EX01/redirected.txt. Préserver les octets et laisser la source en place.

### EX01-C03 — Extraire les incidents (16 pts)

Écrire dans /var/lib/ex200-work/EX01/errors.txt les lignes de /srv/ex200-exam-input/EX01/events.log dont le niveau est ERROR, dans l’ordre et sans modification. Les champs sont séparés par un espace.

### EX01-C04 — Session distante (16 pts)

Ouvrir une vraie session depuis server02 vers exam01 avec le compte exam-candidate. Confirmer l’empreinte hôte sur la console avant l’accès. Présenter le nom et l’UID obtenus.

### EX01-C05 — Changer de compte (16 pts)

Depuis la console multi-utilisateur, passer au compte operator01 dans une session de ce compte et montrer l’UID, le groupe principal et le dossier personnel utilisés. L’observateur consigne le passage. Effectuer ce passage après la création du compte demandée par la tâche Identités.

### EX01-C06 — Transmettre une archive (16 pts)

Créer /var/lib/ex200-work/EX01/backup.tar.gz en compression gzip. L’archive contient exactement source.txt et events.log de /srv/ex200-exam-input/EX01, par leur nom simple et avec leurs octets intacts.

### EX01-C07 — Éditer un fichier (16 pts)

Créer /var/lib/ex200-work/EX01/notice.txt avec la ligne « EX01 admissible » et un saut de ligne final.

### EX01-C08 — Réorganiser la livraison (16 pts)

Déplacer /var/lib/ex200-work/EX01/incoming.txt vers /var/lib/ex200-work/EX01/outgoing.txt, sans écraser d’autres données ni changer son contenu. Le chemin de départ doit disparaître.

### EX01-C09 — Créer les liens (16 pts)

Dans /var/lib/ex200-work/EX01, conserver links-source.txt. Créer links-hard comme lien physique vers ce fichier et links-symbolic comme lien symbolique relatif ciblant exactement links-source.txt.

### EX01-C10 — Appliquer des permissions (16 pts)

Rendre /var/lib/ex200-work/EX01/access.txt lisible et inscriptible par son propriétaire, lisible par son groupe et inaccessible aux autres. Le mode final du fichier est 0640.

### EX01-C11 — Consulter la documentation locale (16 pts)

Retrouver hors ligne une référence pertinente dans man, info et /usr/share/doc. Expliquer une option de vérification de fichier et démontrer son effet dans la séance.

## EX01-T04 — Exploitation

### EX01-C12 — Transférer sur le pair (16 pts)

Depuis exam01, transférer /srv/ex200-exam-input/EX01/source.txt vers le compte apprenant sur server02 sous le nom EX01-received.txt. Confirmer l’empreinte SSH indépendamment et obtenir sur le pair le même SHA-256 que l’original.

## EX01-T06 — Systèmes de fichiers

### EX01-C13 — Rétablir l’accès d’équipe (16 pts)

Sous /var/lib/ex200-work/EX01, obtenir shared comme répertoire de groupe atelier01 (GID 46101) avec mode 2770. Un membre doit pouvoir écrire, un compte étranger doit être refusé.

### EX01-C14 — Confirmer l’accès effectif (16 pts)

Un membre doit pouvoir écrire dans shared et un compte étranger doit être refusé.

## EX01-T09 — Utilisateurs et groupes

### EX01-C15 — Cycle d’un compte local (16 pts)

Livrer operator01 UID 46011, shell /bin/bash et home /home/operator01. Retirer obsolete-01 et préserver les autres comptes.

### EX01-C16 — Vieillissement de mot de passe (15 pts)

Sous le compte operator01, configurer un mot de passe de séance actif, minimum 1 jour, maximum 60 et avertissement 7. Le secret reste privé.

### EX01-C17 — Groupe d’équipe (15 pts)

Livrer atelier01 de GID 46101, avec operator01 comme seul membre supplémentaire déclaré de ce groupe local. Préserver les autres groupes.

### EX01-C18 — Délégation ciblée (15 pts)

Permettre à operator01 de consulter avec sudo « /usr/bin/systemctl --no-pager status sshd.service ». L’exécution de /usr/bin/id sous sudo doit être refusée. Préserver les délégations existantes. Limiter cette identité aux groupes operator01, atelier01 et à cette seule règle sudo.

## EX01-T10 — Sécurité

### EX01-C19 — Masque de création (15 pts)

Dans une nouvelle session de connexion exam-candidate, le masque par défaut est 0027. Vérifier l’effet sur un nouveau fichier et un nouveau répertoire sans toucher aux modes existants.
