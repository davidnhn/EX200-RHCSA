# Provisionnement VirtualBox 7.2

Le script Python lit [l’inventaire suivi](../inventories/lab.example.yaml). Il crée quatre définitions x86 UEFI et des disques VDI dynamiques sous `local/vms/`. Les noms VirtualBox portent le préfixe `EX200-`. Les noms Linux restent `infra01`, `server01`, `server02` et `exam01`. Le script n’importe ni ne modifie les VM d’autres préparations.

Depuis PowerShell à la racine, installer PyYAML dans un environnement Python de travail, puis lancer le plan en lecture seule et son application si nécessaire.

```powershell
python infrastructure/virtualbox/provision.py
python infrastructure/virtualbox/provision.py --apply
```

`--vboxmanage` indique l’exécutable si son emplacement diffère. L’application refuse un nom enregistré avec un UUID étranger ou un chemin incompatible. Le UUID réservé et l’état de préparation sont conservés dans le fichier local ignoré. Une exécution interrompue reprend les étapes incomplètes qui peuvent être identifiées. En cas de registre ou dossier orphelin, inspecter la cible avant reprise. Un fichier `provision.lock` subsistant après un arrêt externe se traite après avoir constaté que le processus indiqué est terminé. Préserver le fichier d’état.

Pour attacher l’ISO, fournir le fichier téléchargé et le SHA-256 publié pour cette version, puis répéter en ajoutant `--apply`. La comparaison est effectuée avant tout attachement. Prévoir un fichier distinct si la révision change.

```powershell
python infrastructure/virtualbox/provision.py --iso C:/chemin/rhel-10-x86_64-dvd.iso --sha256 EMPREINTE_OFFICIELLE --iso-role server01
```

Pour changer le réseau des VM de soutien, arrêter `EX200-infra01` et `EX200-server02`, utiliser `--profile exam --apply`, puis sélectionner le profil réseau correspondant dans chaque console invitée. Revenir avec `--profile training --apply`. Le changement de rattachement n’active pas à lui seul une autre configuration IP dans RHEL. Avant de qualifier l’isolement, contrôler également les autres cartes, les dossiers partagés et les plages internes.

Le contrôle en lecture seule `python infrastructure/virtualbox/provision.py --audit-isolation training` vérifie les quatre VM et les rattachements étrangers éventuels. Utiliser `exam` après la bascule des VM de soutien. La [qualification des invités](../../docs/qualification-rhel10.md) complète cet audit.

Chaque VM reçoit son disque système sur SATA 0. Pour `server01` et `exam01`, SATA 1 et 2 fournissent les deux disques de 8 Gio. SATA 3 est réservé au lecteur optique. Dans l’installateur Anaconda, identifier le seul disque système de 30 Gio et garder les disques d’exercice intacts. [Référence VBoxManage](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/vboxmanage.html)
