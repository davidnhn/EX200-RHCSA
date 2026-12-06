# Mesurer une acquisition NTP

| Outil | Commande, interprétation et effets |
| --- | --- |
| Horloges | timedatectl status affiche heure locale, UTC, RTC, fuseau et état déclaré de synchronisation. Afficher l’état avant de modifier le client. |
| Sources | chronyc -n sources -v désactive la résolution de noms inverses et précise les colonnes. MS, Stratum, Poll, Reach, LastRx et Last sample donnent mode, choix, cadence et mesure récente. -c rend les données CSV pour le validateur. |
| Qualité | chronyc tracking indique Reference ID, Stratum, System time, Last offset, RMS offset, fréquence, Root delay et Leap status. Lire les unités et le signe. Tester une correction de moins de 100 ms pour ce lab. |
| Historique des mesures | chronyc sourcestats expose nombre d’échantillons, historique, correction et écart-type. chronyc activity compte les sources vues en ligne, hors ligne et non résolues. |
| Attente | chronyc waitsync 24 0.1 0 5 effectue jusqu’à 24 essais à 5 s d’intervalle, avec correction restante < 0,1 s et aucune borne de skew. Vérifier ensuite la source exacte. |
| Déclarer un client | server ADRESSE iburst désigne une source unique et accélère l’échantillonnage initial. pool NOM désigne plusieurs serveurs potentiels derrière un nom. minpoll 4 et maxpoll 6 imposent 2^4 à 2^6 secondes pour la séance. |
| Déclarer un serveur | local stratum 10 fait de l’horloge locale une référence en réseau isolé. allow CIDR autorise des clients NTP. La commande de gestion à distance de chronyc est distincte du protocole NTP UDP 123. |
| Recharger et contrôler | sudo chronyd -p imprime la configuration analysée. sudo systemctl restart chronyd.service recharge /etc/chrony.conf. Vérifier syntaxe, journal et réponse effective avant reboot, puis rejouer les contrôles. |

Références locales · man chrony.conf, chronyd, chronyc et timedatectl.
