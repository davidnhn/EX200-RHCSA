# Écarts entre EX200 sur RHEL 9.3 et RHEL 10

La colonne RHEL 9.3 correspond à **EX200V93K** dans l’archive Red Hat. Les versions 9.0 et 9.3 disposent de sections distinctes dans ce document. La colonne RHEL 10 suit la rubrique Objectifs de la fiche actuelle. Vérification le 5 décembre 2026. [Archive Red Hat par version](https://learn.redhat.com/jfvwy86652/attachments/jfvwy86652/Linux/3795/1/Red%20Hat%20Certification%20Exam%20Objectives%20by%20Version.pdf#page=15) · [Fiche EX200 RHEL 10](https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam)

| Sujet | EX200V93K | EX200 sur RHEL 10 | Conséquence pour les labs |
| --- | --- | --- | --- |
| RPM et dépôts | Installation et mise à jour dans la maintenance | Quatre objectifs regroupent RPM et Flatpak, et l’objectif de maintenance des paquets subsiste | P06 et P07 traitent cycle RPM, dépôts et provenance. |
| Flatpak | Aucune puce dans le référentiel 9.3 | Deux objectifs explicites, remotes et opérations sur les applications | P08 couvre les deux portées et un dépôt local autonome. |
| Planification | `at` et cron | `at`, cron et timers systemd | P15 fait exécuter une tâche avec chaque mécanisme. |
| Conteneurs | Domaine explicite avec Podman et Skopeo. Containerfile figure dans la section historique EX200V9K de l’archive. | Aucune puce dédiée dans la liste détaillée | Complément facultatif. |
| Répertoires SGID collaboratifs | Objectif explicite | Compétence utile dans les scénarios de permissions, sans puce dédiée | P05 l’utilise pour enseigner l’héritage de groupe et le diagnostic des droits. |
| ACL POSIX | Aucune puce explicite dans la section 9.3 consultée | Aucune puce explicite | `setfacl` et `getfacl` restent facultatifs. |
| SELinux | Modes, contextes, ports, booléens et une puce dédiée au diagnostic des refus courants | Modes, contextes, ports et booléens. Le diagnostic reste utile pour les preuves opérationnelles. | P23 et P24 utilisent les AVC dans les corrections. |

Sur la plateforme RHEL 10, NetworkManager a abandonné la lecture des profils réseau `ifcfg`. Les travaux pratiques ciblent `nmcli` et les profils keyfile de NetworkManager. Pour le poste de référence x86-64, le prévol vérifiera la disponibilité de x86-64-v3 dans la VM. [Notes d’adoption de RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/pdf/considerations_in_adopting_rhel_10/Red_Hat_Enterprise_Linux-10-Considerations_in_adopting_RHEL_10-en-US.pdf) · [Architectures](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/10.0_release_notes/architectures)
