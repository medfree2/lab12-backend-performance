# Vérification locale des plans JMeter

Le 03/12/2026, les deux plans ont été exécutés contre la véritable API Laravel démarrée avec une base SQLite de test, un utilisateur concurrent et une durée de 2 secondes. Le scénario de lecture a exécuté 16 requêtes sans erreur ; le cycle CRUD a exécuté 10 requêtes sans erreur. Ces essais valident les plans XML et les extracteurs d’identifiants ; ils ne constituent pas les mesures comparatives MySQL du Lab 12.

Les mesures comparatives complètes proviennent exclusivement des jobs GitHub Actions utilisant Docker Compose et MySQL, avec 10, 50, 100 et 200 utilisateurs. Elles sont conservées séparément dans les JTL et le rapport comparatif.
