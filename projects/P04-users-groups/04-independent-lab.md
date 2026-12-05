# Attribuer des accès à Bois du Nord

## A · Cycle de vie

Créer les groupes et comptes permanents de [l’annuaire](fixtures/roles.tsv), avec les UID, GID, shells et affiliations indiqués. Modifier le commentaire de l’analyste pour la valeur `Analyste exploitation`. L’analyste, le relecteur et l’intervenant externe ont chacun un répertoire personnel. Le compte de service reste sans session interactive et sans home créé. Livrer la preuve des comptes et groupes temporaires créés, modifiés puis retirés.

## B · Politique de connexion

Attribuer à l’analyste un mot de passe de lab saisi interactivement. Fixer un âge minimum de 1 jour, un maximum de 45 jours, un avertissement 7 jours avant expiration et une expiration du compte au 31 décembre 2099. Déléguer à cet analyste uniquement la consultation de la disponibilité de `sshd.service` via systemctl, sans demander un mot de passe sudo pour cette action. Vérifier un succès et le refus d’une autre consultation sous l’identité concernée. Démontrer le changement d’identité en cible multi-utilisateur.
