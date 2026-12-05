# Contrôles du dépôt

Le lot 1 utilise le contrôle statique suivant, depuis la racine.

```text
python3 scripts/check-curriculum.py
```

Le workflow GitHub Actions répète ce contrôle et analyse la syntaxe des YAML. Les lots qui introduisent des scripts Bash ajoutent ShellCheck et shfmt, puis des cas Bats pour la logique et les garde-fous. Les tests d’intégration interrogent les services et dépôts concernés. Décrire dans le [protocole VM](../docs/vm-validation.md) les scénarios réels et leurs preuves après redémarrage.

Reproduire au minimum un cas négatif par assertion importante et conserver le code retour. Pour les garde-fous, vérifier que les cibles inconnues sont refusées avant la première mutation. Les tests statiques et unitaires doivent s’exécuter sans droits d’administration et sans ressources de laboratoire.
