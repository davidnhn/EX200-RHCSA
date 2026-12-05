# Virtualisation, démarrage et isolement

Une définition VirtualBox contient le firmware, les cartes, les ports du contrôleur et le lien vers chaque média. Un VDI dynamique croît lors des écritures de l’invité. Un snapshot à froid fige un point de départ tandis que les écritures ultérieures partent dans une chaîne de médias différentiels. Une restauration doit être éprouvée avec des disques d’exercice et un fichier témoin.

L’UUID VirtualBox identifie l’enregistrement sur l’hôte. L’UUID DMI est relu dans l’invité et sert à la garde locale. Cataloguer les deux. L’UUID du VDI, son port SATA, le lien `by-id` et `ID_PATH` relient un rôle logique à un périphérique précis. Les noms `/dev/sdX` dépendent de l’ordre d’énumération.

Une carte en réseau interne ne partage son segment qu’avec les VM rattachées. La portée d’une adresse ULA IPv6 reste privée. Une connexion client réussie ne prouve ni l’absence d’une seconde carte NAT ni l’absence d’une route via un pair. Combiner inventaire VirtualBox, routes des deux familles et essais DNS. Le CPU x86-64-v3 doit être effectivement visible depuis l’invité. Sous Windows, les propriétés WMI de VT-x peuvent apparaître fausses quand un hyperviseur est déjà actif.
