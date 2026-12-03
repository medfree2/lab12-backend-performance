# Rapport comparatif — mesures réelles

Les valeurs proviennent exclusivement des fichiers JTL et des métriques Docker.

| API | Utilisateurs | Scénario | Répétition | Profil | Moyenne ms | P95 ms | req/s | Erreurs % | CPU moyen % | Mémoire max MiB |
|---|---:|---|---:|---|---:|---:|---:|---:|---:|---:|
| express | 10 | crud | 1 | complet | 7.9 | 55 | 1207.67 | 0.0 | 47.73 | 41.53 |
| laravel | 10 | crud | 1 | complet | 142.69 | 231 | 67.02 | 0.0 | 45.44 | 45.37 |
| spring | 10 | crud | 1 | complet | 41.39 | 95 | 231.17 | 0.0 | 47.2 | 263.3 |
| express | 10 | read | 1 | complet | 5.16 | 52 | 1858.14 | 0.0 | 45.9 | 38.3 |
| laravel | 10 | read | 1 | complet | 119.74 | 194 | 80.37 | 0.0 | 45.16 | 47.62 |
| spring | 10 | read | 1 | complet | 37.78 | 97 | 254.22 | 0.0 | 46.37 | 248.0 |
| express | 50 | crud | 1 | complet | 39.76 | 91 | 1204.49 | 0.0 | 49.03 | 53.53 |
| laravel | 50 | crud | 1 | complet | 709.72 | 796 | 67.41 | 0.0 | 50.39 | 52.67 |
| spring | 50 | crud | 1 | complet | 193.92 | 491 | 246.71 | 0.0 | 48.8 | 289.0 |
| express | 50 | read | 1 | complet | 29.75 | 83 | 1610.82 | 0.0 | 48.0 | 52.84 |
| laravel | 50 | read | 1 | complet | 649.37 | 707 | 73.7 | 0.0 | 49.79 | 48.18 |
| spring | 50 | read | 1 | complet | 170.24 | 491 | 281.73 | 0.0 | 48.44 | 265.8 |
| express | 100 | crud | 1 | complet | 145.57 | 259 | 658.24 | 0.0 | 49.79 | 54.85 |
| laravel | 100 | crud | 1 | complet | 1459.04 | 1699 | 65.46 | 0.0 | 51.41 | 51.08 |
| spring | 100 | crud | 1 | complet | 187.45 | 536 | 510.89 | 0.0 | 46.15 | 311.4 |
| express | 100 | read | 1 | complet | 105.04 | 180 | 912.78 | 0.0 | 48.99 | 53.92 |
| laravel | 100 | read | 1 | complet | 1353.17 | 1599 | 70.6 | 0.0 | 51.61 | 50.29 |
| spring | 100 | read | 1 | complet | 173.2 | 591 | 553.43 | 0.0 | 47.78 | 283.3 |
| express | 200 | crud | 1 | complet | 299.55 | 641 | 639.71 | 0.0 | 38.67 | 56.31 |
| laravel | 200 | crud | 1 | complet | 3640.52 | 3986 | 52.29 | 0.0 | 51.47 | 57.42 |
| spring | 200 | crud | 1 | complet | 258.56 | 711 | 741.11 | 0.0 | 49.29 | 371.6 |
| express | 200 | read | 1 | complet | 168.6 | 215 | 1137.17 | 0.0 | 48.34 | 55.97 |
| laravel | 200 | read | 1 | complet | 3175.82 | 3407 | 60.0 | 0.0 | 51.14 | 52.58 |
| spring | 200 | read | 1 | complet | 200.86 | 705 | 954.09 | 0.0 | 48.58 | 336.7 |

## Analyse et limites

Comparer à scénario et charge identiques. Le débit CRUD compte les requêtes HTTP, pas les transactions métier complètes. Les écritures créent puis modifient et suppriment des identifiants propres à chaque thread ; les lignes initiales ne sont pas supprimées. La base est remise à zéro avant chaque mesure.

Les limites Docker sont identiques en mémoire totale ; Laravel inclut FPM et nginx, avec 0.1 CPU supplémentaire pour nginx. La JVM est préchauffée par 30 requêtes, ce qui ne garantit pas la stabilisation du JIT. CPU et mémoire sont échantillonnés : ils ne représentent pas des pics continus. Les runners GitHub partagent des ressources et peuvent varier entre jobs. Les profils courts servent à vérifier le protocole, sans conclure sur une hiérarchie de performance.

Pour une étude de capacité, utiliser les durées complètes 60/120/180/240 secondes, répéter au moins 3 fois sur la même machine, alterner l’ordre des frameworks et comparer les médianes. Aucune technologie ne domine systématiquement.
