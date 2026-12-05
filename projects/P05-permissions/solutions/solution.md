# Correction P05

Sur `server01`, avec les comptes P04 disponibles et le parent vierge.

```bash
install -d -m 0755 -o root -g root /srv/rhcsa-collab
install -d -m 2770 -o root -g rhcsa-ops /srv/rhcsa-collab/team
install -d -m 3770 -o root -g rhcsa-ops /srv/rhcsa-collab/drop
install -m 0644 -o root -g root configs/rhcsa-collab.sh.example /etc/profile.d/rhcsa-collab.sh
runuser -l rhcsa-analyst -c 'printf "%s\n" "Passation vérifiée" > /srv/rhcsa-collab/team/handover.txt'
namei -l /srv/rhcsa-collab/team/handover.txt
```

Vérifier le mode 0660 du fichier créé sous l’identité de l’analyste. Le script de profil ouvre une nouvelle session avec le masque 0007 pour les deux comptes ciblés. Les autres comptes gardent les règles du système. Tester en session fraîche après redémarrage. Vérifier que les sondes du validateur font échouer un accès de l’intervenant externe et le retrait d’une sonde du dépôt par un second membre.

Incident 1. Enlever une traversée sur un parent dans un arbre jetable, observer avec `namei -l` sous root puis avec `runuser`. Corriger seulement le parent fautif et vérifier les refus voulus. Incident 2. Comparer SGID et groupe du conteneur au mode créé, puis consulter le masque et les groupes en session fraîche. Remédier au mécanisme de création et traiter les objets déjà créés séparément. Garder enforcing et consulter AVC si un refus subsiste.
