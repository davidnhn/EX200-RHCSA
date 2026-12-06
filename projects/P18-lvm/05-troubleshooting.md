# Incidents LVM

## P18-I01

Le PV est bien présent, mais vgextend refuse le second média ou l’associe à un autre VG existant. Comparer les identités LVM, system.devices et les signatures au plan approuvé.

## P18-I02

lvs affiche la nouvelle taille alors que df reste stable. Vérifier quel système de fichiers est réellement monté, par quel UUID et comment sa croissance a été demandée. Confirmer les témoins avant la reprise de l’opération.
