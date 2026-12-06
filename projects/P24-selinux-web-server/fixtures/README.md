# Données et ports

| Jeu | Port | Témoin local | Backend infra01 |
| --- | --- | --- | --- |
| guided | 18181 | EX200 P24 guided | EX200 P24 backend guided |
| autonomous | 18182 | EX200 P24 autonomous | EX200 P24 backend autonomous |
| challenge | 18183 | EX200 P24 challenge | EX200 P24 backend challenge |

Les témoins probe.txt se terminent par un retour à la ligne. Le second fichier local holdback.txt porte un type refusé par le domaine httpd_t, avec des droits Unix de lecture contrôlés.
