# Incidents Chrony

## P16-I01

chronyd est actif, mais la source affichée n’est jamais sélectionnée et Reach reste à zéro. Vérifier le routage, la bonne famille et l’adresse du pair, l’écoute côté infra01 et le port UDP 123 de la zone. Distinguer une mauvaise adresse d’un filtrage.

## P16-I02

La source fonctionne immédiatement après une commande chronyc, mais a disparu au redémarrage. Vérifier chronyd -p, les inclusions et l’emplacement du fichier .sources, puis la source courante et la valeur de Leap status.
