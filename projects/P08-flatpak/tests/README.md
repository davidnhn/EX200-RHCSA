# Recette P08

Les cas automatisés sont identifiés dans le [manifeste](../objectives.yaml). Appliquer le [protocole de validation](../../../docs/vm-validation.md) sur RHEL 10 à part.

## P08-M01

Préparer une installation utilisateur et système à partir d’états vierges. Capturer l’empreinte vérifiée, la liste des refs, les commits avant et après update et les sorties CLI.

## P08-M02

Reproduire l’erreur avec le canal missing-runtime sans runtime installé dans cette portée, puis rétablir le remote complet. Vérifier de nouveau les résultats après un vrai reboot.

Suivre le [détail du diagnostic et la matrice des deux portées](diagnostic-deployment.md) pour distinguer connexion D-Bus, sélection du runtime, rejet de signature et refus de provenance.
