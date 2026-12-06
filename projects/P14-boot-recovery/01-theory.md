# Du firmware à la session administrateur

```mermaid
flowchart TD
    EFI[UEFI · entrée de boot et partition EFI] --> GRUB[GRUB 2 · sélection du noyau et des options BLS]
    GRUB --> K[Noyau · initialise CPU, mémoire et pilotes]
    K --> I[initramfs · assemble et monte la vraie racine]
    I --> S[systemd PID 1 · unités et cible de démarrage]
    S --> T[Console multi-user, graphical, rescue ou emergency]
```

UEFI lance le programme EFI depuis le volume de démarrage. GRUB choisit une entrée. Sur RHEL 10, les snippets Boot Loader Specification sous /boot/loader/entries décrivent les images du noyau, initramfs et arguments. Une sélection GRUB ponctuelle modifie la ligne remise au noyau pour un seul démarrage. grubby permet d’ajuster une entrée installée. Une modification de l’entrée et la preuve d’application dans /proc/cmdline sont deux observations distinctes. En mode UEFI, ne pas générer une configuration GRUB complète pour un changement sur une seule entrée.

L’initramfs fournit les pilotes et l’espace utilisateur précoces qui trouvent la vraie racine, assemblent ses volumes si nécessaire puis y transfèrent l’exécution. Un arrêt dans cet espace peut survenir avant que systemd ne puisse activer le moindre service de la vraie racine. Il faut alors observer la console et les messages du noyau. Un shell lancé par le support de secours peut assembler et monter la racine installée. Un chroot change la racine apparente du processus. Identifier le système et le montage avant une intervention d’administration. Les exercices de récupération se déroulent exclusivement dans une VM EX200 jetable avec console et snapshot.

multi-user.target atteint le fonctionnement multi-utilisateur usuel. graphical.target ajoute normalement un gestionnaire graphique et dépend de multi-user.target. rescue.target monte normalement le système local et propose une maintenance. emergency.target démarre avec un ensemble minimal et la racine peut rester en lecture seule. La disponibilité d’un shell de maintenance dépend notamment de sulogin et du compte root. Une cible ponctuelle peut être portée par systemd.unit= dans la ligne noyau. systemctl set-default règle le lien de défaut des boots suivants. isolate agit sur le boot courant et peut interrompre des services et des sessions. Un arrêt normal demande la terminaison ordonnée des unités, la synchronisation des écritures et le démontage, puis éteint l’invité ou redémarre.

Un fichier modifié depuis un environnement externe peut nécessiter un réétiquetage SELinux. Après une réparation, vérifier la politique enforcing et le contexte attendu des fichiers modifiés sans divulguer leur contenu. Si la procédure prise sur le RHEL installé requiert un réétiquetage global, garder la console accessible jusqu’à sa fin.
