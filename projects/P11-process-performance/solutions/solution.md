# Correction P11

Pour autonomous, lancer les charges CPU et mémoire avec des marqueurs distincts du jeu autonomous. Pour challenge, employer le mode challenge et remplacer 11 par 15. Associer chaque tuple au rôle de sa charge. Faire la mesure initiale avec ps, puis la mesure sous charge dans top. Le moyen sûr d’arrêter le worker mémoire est d’adresser TERM à son tuple depuis son compte de lancement.

```bash
# L'UID et le tick sont contrôlés par inspect avant d'ajuster le job possédé.
bash scripts/workload.sh "$lab_id" "$dmi" inspect autonomous cpu "$cpu_token" "$cpu_pid" "$cpu_tick"
renice -n 11 -p "$cpu_pid"
# Donner à la sonde privilégiée le nom du compte non-root et le tuple CPU.
sudo bash scripts/validate.sh "$lab_id" "$dmi" autonomous "$USER" "$cpu_pid" "$cpu_tick" "$cpu_token"
# Le helper adresse l'instance par pidfd et préserve le worker CPU.
bash scripts/workload.sh "$lab_id" "$dmi" TERM autonomous memory "$mem_token" "$mem_pid" "$mem_tick"
```

Activer tuned.service et appliquer virtual-guest avant le contrôle. Une fois la VM redémarrée, rejouer les assertions TuneD. P11-I01 vient d’un changement d’identité ou d’une valeur NI dont la baisse est refusée. Comparer les ticks, repartir d’un nouveau worker et modifier seulement son NI vers une valeur permise. P11-I02 se traite d’abord par la vérification du profil installé et les diagnostics dans journalctl -u tuned.service. Réappliquer le profil autorisé et vérifier les réglages ainsi que le boot suivant, puis rétablir l’état initial.
