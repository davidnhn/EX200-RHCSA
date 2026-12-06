# Capacités et témoins

| Jeu | XFS initial → final | ext4 initial → final | LV temporaire |
| --- | --- | --- | --- |
| guided | 512 → 1024 Mio | 768 → 1536 Mio | 64 Mio |
| autonomous | 768 → 1536 Mio | 768 → 2048 Mio | 96 Mio |
| challenge | 1024 → 2048 Mio | 1024 → 2560 Mio | 128 Mio |

Chaque FS reçoit un fichier witness.txt différent contenant un relevé fictif de séance. Calculer et conserver son empreinte et la taille FS initiale avant la croissance, hors des volumes modifiés.
