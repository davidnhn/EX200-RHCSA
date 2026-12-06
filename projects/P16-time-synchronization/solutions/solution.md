# Correction P16

Pour autonomous, adapter la ligne server au point IPv6 imposé et vérifier route et allow IPv6. Pour challenge, déclarer un sourcedir réservé au lab dans chrony.conf, puis placer server 10.200.10.10 iburst minpoll 4 maxpoll 6 dans un fichier .sources de ce répertoire. Vérifier chronyd -p et reprendre le guidé pour la relecture, la relance et l’attente bornée.

```bash
# Désactiver la résolution DNS du nom affiché et demander le format stable.
chronyc -n -c sources
chronyc -n -c tracking
# Le validateur contrôle la VM, le démon et la source effectivement retenue.
sudo bash scripts/validate.sh "$lab_id" "$dmi" autonomous
```

P16-I01. Une source indisponible répond avec une sélection absente et une réception nulle sur un client vierge. Comparer route, adresse configurée, zone et ss côté infra01. Corriger la cause et rejouer waitsync sur le client. En IPv6, la famille du serveur et l’autorisation du préfixe doivent concorder. P16-I02. Réintégrer la source dans les fichiers réellement chargés, éliminer l’ambiguïté d’un ajout runtime et vérifier les nouveaux boots. Pour la restauration, rétablir les réglages Chrony et firewalld exacts du snapshot, puis établir de nouveau l’état du réseau isolé.
