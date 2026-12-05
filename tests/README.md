# Contrôles du dépôt

Depuis la racine, avec Python 3.10+ et PyYAML.

```text
python3 scripts/check-curriculum.py
python3 -m unittest discover -s tests/unit
bats tests/safety tests/integration
```

Le workflow GitHub Actions répète ces contrôles, analyse la syntaxe des YAML et vérifie les scripts avec ShellCheck et `shfmt -i 4 -ci`. Les suites Bats emploient des fixtures locales pour les préparations et validateurs P01–P03, ainsi que des entrées synthétiques pour la politique de garde. Les tests de droits, de transfert et de persistance réels restent associés aux VM dans le [protocole de validation](../docs/vm-validation.md).

Reproduire au minimum un cas négatif par assertion importante et conserver le code retour. Pour les garde-fous, vérifier que les cibles inconnues sont refusées avant la première mutation. Les tests statiques et unitaires doivent s’exécuter sans droits d’administration et sans ressources de laboratoire.
