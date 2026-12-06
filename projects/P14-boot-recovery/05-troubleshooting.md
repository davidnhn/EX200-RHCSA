# Incidents de démarrage

## P14-I01

La VM démarre en maintenance alors que le défaut lu est multi-user.target. Chercher dans /proc/cmdline un systemd.unit=, et dans GRUB l’entrée effectivement utilisée. Vérifier si la valeur a été ajoutée pour une seule tentative.

## P14-I02

Une réparation du compte fictif a été annoncée réussie, mais la connexion normale reste bloquée en enforcing. Vérifier la racine modifiée, le contexte SELinux du fichier concerné et les AVC. Ne garder aucun hash ou mot de passe dans le rapport.
