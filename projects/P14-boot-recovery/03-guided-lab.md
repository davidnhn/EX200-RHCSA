# Cinq gestes en console VirtualBox

Avant chaque geste, confirmer le nom de la VM désignée, son UUID DMI, sa marque de lab, son VDI système inventorié et le snapshot à froid restaurable. Utiliser EX200-server01 pour la recette nominale. Pour la récupération administrateur, utiliser un clone EX200 jetable réinscrit avec son propre DMI dans l’inventaire. Ouvrir la console avant toute action. Garder le prévol et les preuves de boot localement.

## P14-G01

Depuis une session normale, capturer l’identité et le boot ID. Lancer sudo systemctl reboot, constater le retour de la console et relever un autre boot ID. Terminer l’exercice par sudo systemctl poweroff, observer poweroff dans VirtualBox et démarrer à froid pour voir le retour. Le bouton de coupure du courant VirtualBox ne donne pas les mêmes garanties.

## P14-G02

Dans GRUB, sélectionner l’entrée autorisée et utiliser e pour l’éditer. Ajouter systemd.unit=rescue.target à la ligne linux, puis démarrer avec Ctrl-X. Constater la présence de la cible et l’état des montages. Répéter depuis un état initial restauré avec emergency.target et expliquer la différence. Les mots de passe et les réglages sulogin du clone déterminent la possibilité d’ouvrir la session de maintenance. Revenir à une entrée non éditée et vérifier le défaut inchangé.

## P14-G03

Simuler la perte de l’accès administrateur sur le clone avec un compte fictif déjà identifié. Utiliser le DVD officiel de la même famille RHEL 10 et son menu Troubleshooting, puis Rescue. En lecture seule d’abord, reconnaître le DMI, le volume monté sous /mnt/sysroot et sa marque privée. Reprendre en mode de montage accessible en écriture seulement après cette vérification depuis la console. L’étape de correction et les contrôles SELinux sont détaillés dans le [corrigé](solutions/solution.md). Retirer le DVD avant le reboot normal. Conserver le relevé d’accès sans mot de passe, de contexte et de mode SELinux, puis restaurer le clone.

## P14-G04

Dans la VM de référence, relever systemctl get-default et les cibles disponibles. Un démarrage graphique requiert le gestionnaire graphique installé, facultatif dans le lab minimal. Régler la cible de l’exercice à multi-user.target et vérifier deux fois, dans le boot courant pour la déclaration et après un boot ordinaire pour l’état actif.

## P14-G05

Pour le jeu guided, le paramètre bénin est printk.time=1. Choisir le noyau par défaut constaté et vérifier que cet argument manque au départ ou préparer un snapshot approprié. Appliquer sur cette seule entrée.

```bash
# Afficher et confirmer le chemin exact avant de modifier cette entrée.
kernel=$(sudo grubby --default-kernel)
sudo grubby --info "$kernel"
sudo grubby --update-kernel="$kernel" --args='printk.time=1'
sudo grubby --info "$kernel"
cat /proc/cmdline
```

L’argument persistant apparaît avant le redémarrage dans l’entrée choisie. Après reboot normal, vérifier son application et la cible par défaut. Rétablir l’argument d’origine sur la même entrée ou restaurer le snapshot.

## P14-G06

Répéter la récupération du compte administrateur fictif sur un nouveau snapshot du clone et sans média attaché. Suivre la [recette GRUB](09-recovery-with-grub.md) pour contrôler l’environnement dracut, la vraie racine, le réétiquetage et la connexion de reprise. Comparer les résultats à la séance P14-G03 et restaurer le clone.
