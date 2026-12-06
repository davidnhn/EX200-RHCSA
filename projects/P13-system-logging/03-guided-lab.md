# Retrouver un événement avant la reprise

## P13-G01

Dans server01 qualifiée et sous snapshot, observer l’état initial avec cat-config et --list-boots. Créer le drop-in /etc/systemd/journald.conf.d/90-ex200-p13.conf depuis [l’exemple](configs/90-ex200-p13.conf) après avoir vérifié sa priorité et les réglages existants. Redémarrer uniquement journald avec systemctl restart systemd-journald.service, puis demander le flush. Laisser rsyslog en l’état et relever s’il est disponible.

```bash
scenario=guided
token=$(od -An -N8 -tx1 /dev/urandom | tr -d ' \n')
unit="ex200-p13-$scenario-$token.service"
# --wait collecte le résultat et --collect nettoie l'unité transitoire terminée.
# SyslogLevel associe notice (5) à stdout du processus simple.
sudo systemd-run --unit="$unit" --wait --collect --property=SyslogLevel=notice \
    /usr/bin/printf '%s\n' "EX200 P13 $scenario $token"
sudo journalctl -b -u "$unit" -p notice --no-pager
sudo journalctl --flush
sudo journalctl --sync
```

Conserver le token et la preuve de boot dans un dossier privé. Le validateur normal doit retrouver l’événement exact et laisser la persistance en attente. Redémarrer normalement, capturer une nouvelle preuve, rejouer validate-after-reboot.sh avec ces deux preuves, lab, DMI, scénario et token. Ne pas réémettre le marqueur. Comparer ensuite avec un token inconnu qui doit échouer.

Envoyer aussi un événement distinct via logger. Observer SYSLOG_IDENTIFIER et PRIORITY dans le journal, puis chercher ce témoin dans /var/log/messages si rsyslog le distribue. Inspecter le journal noyau et comparer ses sources et permissions.
