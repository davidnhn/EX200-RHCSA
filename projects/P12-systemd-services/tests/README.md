# Recette P12

Les tests automatisés du [manifeste](../objectives.yaml) couvrent des comportements ciblés. Recueillir les résultats d’exploitation depuis les invités qualifiés et lier les relevés au [protocole de validation](../../../docs/vm-validation.md).

```text
sudo bash scripts/validate.sh LAB_ID ROLE UUID_DMI SCENARIO [--stopped]
sudo bash scripts/validate-after-reboot.sh PREUVE_AVANT PREUVE_APRES LAB_ID ROLE UUID_DMI SCENARIO
```

Les preuves de démarrage sont des lignes citées en arguments distincts et enregistrées localement. Un résultat 1 indique une assertion en échec, 2 une entrée invalide, 3 une cible ou preuve refusée et 4 une observation manquante si les assertions exécutées réussissent. Le code 0 confirme les assertions exécutées.

## P12-M01

Relever état, réponse HTTP et refus après stop sur les deux rôles. Capturer l’écoute et les AVC éventuels.

## P12-M02

Redémarrer server01, capturer ses deux tuples et rejouer le point d’entrée post-reboot. Relancer la sonde depuis server02 après le reboot du serveur, puis après son propre reboot pour qualifier les deux rôles.

Sur l’instance challenge exclusivement, relever `systemctl show -p MainPID -p NRestarts -p RestartUSec -p Restart ex200-p12-http@challenge.service`, le boot ID et la réponse du pair. Confirmer le lab, la console et le compte du seul processus principal. Après validation du responsable, provoquer son échec avec `sudo systemctl kill --kill-whom=main --signal=KILL ex200-p12-http@challenge.service` (vérifier le nom de l’option dans man systemctl). Observer auto-restart puis le retour du service sans appel à start. Relever le journal du même boot, l’écart d’environ cinq secondes, le compteur accru et le nouveau PID, puis tester le pair. Le validateur côté serveur accepte `--restart-proof ANCIEN_PID ANCIEN_NRESTARTS BOOT_ID` à la fin de la commande challenge. Le relevé du journal et du pair reste nécessaire.

Après stop, le contrôle exige ECONNREFUSED. Un délai expiré peut venir d’un filtrage ou d’un chemin silencieux. Une absence de route produit un autre diagnostic TCP, et un mauvais code HTTP implique déjà une connexion établie. Comparer `ip route get 10.200.10.11`, la zone de lab, `ss -ltn` sur le serveur et le journal avant de conclure.
