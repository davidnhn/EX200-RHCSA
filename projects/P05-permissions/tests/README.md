# Recette P05

Les tests versionnés emploient des fixtures ou un espace jetable. La [procédure de persistance](../../../docs/vm-validation.md) lie les observations aux deux démarrages de la même VM.

## P05-M01

En RHEL 10, vérifier les modes de création sous les deux identités et rejouer les cas négatifs du chapitre incidents. Pour isoler le sticky bit, retirer seulement ce bit sur la zone jetable. Vérifier que le retrait d’une sonde tierce réussit alors et que P05-A07 échoue. Introduire séparément un umask incorrect et confirmer P05-A06. Vérifier que les sondes ont disparu après chaque échec. Les tests de fixture simulent la décision de mode et la phase d’échec sans changer les permissions du système.
