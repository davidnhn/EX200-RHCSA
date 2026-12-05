# Autonome P08 · Checklist de maintenance

## P08-E01

Jeu **Checklist**, 40 minutes. Dans une installation système de lab vierge, enregistrer `ex200-flatpak`, clé approuvée, URL initiale `http://10.200.10.10/lab/flatpak/v1`. Installer la branche stable x86_64 de `org.example.Ex200.Checklist` avec le runtime `org.example.Ex200.Platform/x86_64/1`. Mettre à jour depuis la génération v2 du même remote, vérifier le changement de commit et lancer comme utilisateur ordinaire. La sortie finale doit être `EX200 Checklist 2`.

Installer puis retirer le témoin `org.example.Ex200.Inventory` de cette portée. Checklist doit rester absent de la portée utilisateur. Prouver l’origine, la clé approuvée, le runtime, l’absence du témoin et le lancement après redémarrage.

[Indices facultatifs](hints.md)
