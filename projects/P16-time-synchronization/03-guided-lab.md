# Synchroniser server01 avec infra01

## P16-G01

Identifier les deux VM et prendre des snapshots. Sur infra01, reprendre le [socle P00](../P00-lab-environment/configs/services.md), les paramètres [du réseau interne](../../docs/architecture.md) et le [bloc de référence](configs/infra01.chrony.conf). Retirer les pools externes et conserver les options de driftfile et RTC de l’invité. Ouvrir NTP uniquement sur la zone interne. Vérifier la configuration et l’écoute UDP 123 avec ss -lun. Vérifier l’activation durable et le démarrage de chronyd.service sur infra01.

Sur server01, déclarer server 10.200.10.10 iburst minpoll 4 maxpoll 6 dans /etc/chrony.conf, en écartant d’autres sources de ce scénario, y compris d’éventuelles sources dynamiques injectées par un réseau de test. Conserver les réglages locaux appropriés. Exécuter uniquement dans la VM client identifiée.

```bash
# -p affiche la configuration résultante, chemins d'inclusion compris.
sudo chronyd -p
sudo systemctl enable chronyd.service
sudo systemctl restart chronyd.service
# Attente bornée, puis observation de la source et de la correction.
chronyc waitsync 24 0.1 0 5
chronyc -n sources -v
chronyc -n tracking
chronyc -n sourcestats
chronyc activity
```

Vérifier ^* devant l’adresse, la réponse récente, stratum 10 côté source et 11 côté client et Leap status Normal. Mesurer l’offset et expliquer la différence entre accord interne et UTC réelle. Rejouer après reboot de server01 avec les preuves avant et après. Observer l’état de la référence au redémarrage de l’infrastructure dans une séance distincte, puis vérifier la reprise client.
