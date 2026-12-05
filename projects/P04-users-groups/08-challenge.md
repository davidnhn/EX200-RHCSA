# Challenge P04 · Équipe d’astreinte

## P04-C01

Temps conseillé **30 minutes** depuis un snapshot propre. Construire le [nouvel annuaire](fixtures/roles-challenge.tsv). Les identités interactives ont un home possédé par leur UID. Le compte de service reste sans home créé et n’accepte pas de session interactive. Respecter les groupes exacts et le commentaire `Coordination astreinte` pour le responsable `rhcsa-lead`.

Pour le responsable, régler 2 jours au minimum, 30 jours au maximum, 5 jours d’avertissement, 14 jours d’inactivité après expiration du mot de passe et une expiration du compte au 30 juin 2098. Sa seule délégation est `/usr/bin/systemctl is-active multi-user.target` comme root sans prompt. Le fragment `/etc/sudoers.d/rhcsa-duty` est détenu par root:root en 0440. Les autres comptes du scénario restent sans délégation. Vérifier une session neuve, la commande attendue, un refus et la persistance.

[Indices facultatifs](hints.md)
