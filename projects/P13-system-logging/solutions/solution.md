# Correction P13

Pour autonomous, adapter la variable scénario et SyslogLevel=warning dans le guidé. Pour challenge, utiliser SyslogLevel=err. Consigner le marqueur et le boot ID avant reboot. Pour la comparaison, lire les champs JSON de la même unité sur les deux boots. L’événement attendu porte exactement la priorité demandée. Utiliser une heure UTC explicitement convertie lorsqu’une fenêtre est demandée.

```bash
# L'UUID du boot initial est conservé dans la preuve. -o json explicite les champs.
sudo journalctl --no-pager -b "$boot_before" -u "$unit" -o json
sudo journalctl --no-pager -b "$boot_after" -u "$unit" -o json
```

P13-I01 survient si Storage=volatile gagne dans les drop-ins ou si le transfert échoue. Déterminer le réglage effectif, corriger la configuration de la VM, relancer journald, émettre un nouveau témoin puis flusher et synchroniser. La génération perdue ne peut pas être reconstituée à partir d’un répertoire vide. P13-I02. Commencer par -u et --list-boots, élargir --since/--until, comparer --utc, puis lire Result et le code du service. Rejouer avec le bon boot et conserver une heure absolue dans le rapport.
