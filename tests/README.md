# Contrôles du dépôt

Depuis la racine, avec Python 3.10+ et PyYAML.

```text
python3 scripts/check-curriculum.py
python3 -m unittest discover -s tests/unit
bats tests/safety tests/integration
```

Le workflow GitHub Actions répète ces contrôles, analyse la syntaxe des YAML et vérifie les scripts avec ShellCheck et `shfmt -i 4 -ci`. Les suites Bats emploient des fixtures locales pour P01–P03 et P06–P10, ainsi que des entrées synthétiques pour la politique de garde. Le test de transport utilise `gpg` pour une signature et des altérations réelles, avec une clé temporaire. Les tests de droits, de transfert, de transactions et de persistance réels suivent le [protocole de validation](../docs/vm-validation.md).

Reproduire au minimum un cas négatif par assertion importante et conserver le code retour. Pour les garde-fous, vérifier que les cibles inconnues sont refusées avant la première mutation. Les tests statiques et unitaires doivent s’exécuter sans droits d’administration et sans ressources de laboratoire.

Exécuter les scripts apprenants sous un compte dédié non privilégié dans une VM d’exercice avec un environnement maîtrisé. Le timeout limite la durée du test et l’environnement réduit stabilise ses entrées. Le processus conserve les droits de son UID sur les fichiers, la session et le réseau. Ces deux mécanismes ne constituent pas une sandbox de sécurité.

Les suites des lots 5 et 6 vérifient les états à risque sur fixtures et les sondes HTTP/TCP sur la boucle locale. Elles n’activent ni profil réseau ni service de sécurité et n’écrivent sur aucun média bloc. Pour les recettes nécessitant root dans l’invité, installer la [copie revue](../docs/trusted-lab-code.md) avant l’exécution.
