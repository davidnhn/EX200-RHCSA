# Valeurs par jeu

| Jeu | A1 ext4 initial | A2 XFS ajouté | LV ext4 | Swap |
| --- | --- | --- | --- | --- |
| guided | 512 Mio | 512 Mio, E19GEXTRA | 1024 Mio | Partition B2 de 256 Mio |
| autonomous | 768 Mio | 640 Mio, E19AEXTRA | 1536 Mio | LV de 384 Mio |
| challenge | 1024 Mio | 768 Mio, E19CEXTRA | 2048 Mio | LV de 512 Mio |

B1 a une capacité de 4096 Mio. Le fichier witness.txt de A1 est fixé avant la séance puis vérifié par SHA-256 après ajout et reboot.
