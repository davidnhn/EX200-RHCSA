# Incidents de persistance

## P19-I01

La VM signale une erreur de montage. findmnt --verify indique une source inconnue, un type contradictoire ou un point absent. Corréler UUID, label, type et répertoire avant de modifier une ligne. Un autre boot a parfois déjà couvert le point avec un FS différent.

## P19-I02

Le montage ponctuel fonctionne, mais il manque après reboot, ou la zone swap reste inactive. Examiner noauto, la syntaxe, les unités générées, leur ordre et le journal du boot. Observer si la signature swap est présente alors que le noyau n’utilise pas la zone.
