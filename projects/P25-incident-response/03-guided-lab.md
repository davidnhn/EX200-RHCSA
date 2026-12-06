# Service interne absent

## P25-G01

Dans le jeu guided, server02 n’obtient plus le témoin HTTP attendu. La fenêtre de déploiement a aussi signalé un retard sur une version du paquet alpha. Garder la console et le snapshot, analyser d’abord le pair et le DNS, puis vérifier le périmètre côté server01.

1. Relever l’heure, le boot et le rôle sur chaque VM. Exécuter P21 avec ses adresses attendues. Tester le chemin par adresse puis le nom depuis le pair pour isoler les couches.
2. Sur server01, comparer systemctl show, l’activation et le véritable socket. Interroger le journal de ce boot. Vérifier la métadonnée du dépôt interne et la version RPM. Conserver la première preuve du défaut avant toute modification.
3. Corriger la cause minimale, vérifier depuis server02, puis refaire les contrôles après reboot, avant tout démarrage manuel.

~~~bash
# Consulter l'instance pédagogique attribuée et le boot courant.
systemctl show -p ActiveState -p SubState -p MainPID ex200-p12-http@guided.service
sudo journalctl -b -u ex200-p12-http@guided.service --no-pager
# Le validateur recueille des résultats, puis demande les observations manuelles.
sudo bash scripts/validate.sh "$lab_id" server01 "$dmi" guided "$iface" "$mac" "$profile"
~~~

N’appliquer ni correction générale ni changement de montage pour faire disparaître un symptôme.
