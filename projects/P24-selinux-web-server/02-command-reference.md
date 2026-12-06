# Étiquettes, booléens et Apache

| Commande | Options et effets |
| --- | --- |
| semanage port -l | Affiche les types, protocoles et listes de ports ou plages de la politique. -C limite aux changements locaux. Comparer la liste à ss -ltnp et vérifier propriétaire et service avant toute écriture. |
| semanage port -a -t http_port_t -p tcp PORT | Ajoute une association de port TCP au type attendu. -m modifie une association existante, opération réservée à une entrée d’exercice autorisée. -d retire l’association locale visée. Aucun port étranger ne doit être réaffecté. |
| semanage fcontext -a -t TYPE '/srv/…(/.*)?' | Définit la règle de chemin pour restaurer les types. Conserver la règle spécifique de holdback.txt et appliquer restorecon -Rv au seul dossier du jeu. |
| getsebool, semanage boolean -l | Lisent respectivement la valeur effective et le résumé de politique. Noter aussi les valeurs locales avec -C. |
| setsebool NOM on, setsebool -P NOM on | Le premier applique maintenant. -P met de plus à jour la politique persistante. Donne accès au domaine pour l’ensemble des opérations conditionnées par ce booléen. |
| httpd -t, httpd -M, ps -eZ | Valident la configuration, montrent les modules chargés et identifient le véritable domaine du processus. |
| ss -ltnp, curl | Distinguent socket et réponse. Utiliser curl --noproxy '*' --max-time 4 -w '%{http_code}\n' vers l’adresse et le port approuvés. Mettre l’adresse IPv6 entre crochets dans l’URL. |
| ausearch --start boot -m AVC -i | Lit les événements disponibles. Comparer permission name_bind, name_connect ou read avec le domaine et la source précise, puis confirmer l’effet après correction. |

**EX200.** Types de ports, associations de fichiers et booléen persistant. **Compléments.** Proxy inverse et lecture des modules Apache.
