# Correction P21

Pour autonomous et challenge, reprendre les propriétés du guidé avec l’UUID du profil destiné à ce jeu et le nom statique correspondant. Comparer nmcli connection show --active et ip -6 address avant l’activation. Les deux routes connectées appartiennent au seul segment interne. La preuve attendue inclut la bannière du pair depuis chaque famille et la même disponibilité après reboot.

P21-I01. Si un autre UUID est actif, identifier sa priorité d’autoconnect puis activer le profil prévu depuis la console. Si l’adresse ou le préfixe est fautif, corriger la seule propriété concernée, puis contrôler voisins, route et écoute dans cet ordre. P21-I02. Comparer /etc/hosts, l’ordre hosts de NSS et les réponses dig. Retirer seulement l’entrée de test qui masque la requête, puis corriger le DNS appliqué au profil et l’enregistrement sur infra01. Vérifier de nouveau A et AAAA via les deux transports. Restaurer le profil initial ou le snapshot lorsque la séance se termine.
