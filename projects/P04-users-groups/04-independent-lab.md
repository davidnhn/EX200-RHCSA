# Autonome P04 · Équipe Bois du Nord

## P04-E01

Depuis un snapshot propre en cible multi-utilisateur, livrer les comptes et groupes de [l’annuaire](fixtures/roles.tsv). Les groupes attendus sont exhaustifs. L’analyste, le relecteur et l’intervenant ont un home possédé par leur UID et un shell interactif. Le compte de service n’a pas de répertoire créé ni de shell utilisable en connexion. Donner à l’analyste le commentaire `Analyste exploitation`.

Pour l’analyste, définir un mot de passe de lab saisi interactivement. Règles : 1 jour minimum, 45 jours maximum, avertissement à 7 jours, délai d’inactivité désactivé et expiration du compte le 31 décembre 2099. Déléguer uniquement la consultation de `sshd.service` via `/usr/bin/systemctl is-active sshd.service`, en tant que root sans prompt, dans le fragment `/etc/sudoers.d/rhcsa-ops` détenu par root:root et en mode 0440. Aucun autre compte du scénario ne reçoit sudo. Montrer une connexion ou un changement d’identité, une consultation autorisée et un refus. Le cycle temporaire appartient à la fiche du guidé, et peut être réalisé séparément.

[Indices facultatifs](hints.md)
