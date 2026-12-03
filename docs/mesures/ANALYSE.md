# Interprétation des mesures

Exécution [47118874539](https://github.com/medfree2/lab12-backend-performance/actions/runs/47118874539) du 3 décembre 2026, commit applicatif `23ac56b4dab67356baefc564f2b68e7e6c09df6b`. Les 12 jobs et le rapport réussissent. Les 24 mesures totalisent **2 000 431 requêtes, sans erreur HTTP**. Les durées complètes et les trois backends ont été vérifiés dans les fichiers réels.

## Résultats observés

Express présente le meilleur débit en lecture pour les quatre charges de cette exécution. À 200 utilisateurs en création/modification/suppression, Spring atteint 741,11 requêtes/s contre 639,71 pour Express : le classement dépend donc du scénario et de la charge. Laravel atteint 60,00 requêtes/s en lecture et 52,29 en écriture à cette charge, avec une latence moyenne supérieure à 3 secondes. L’absence d’erreurs ne signifie pas que cette latence respecte un objectif de service.

Spring consomme davantage de mémoire : entre environ 248 et 372 MiB dans les échantillons, contre environ 38 à 56 MiB pour Express et 45 à 57 MiB pour le couple Laravel/nginx. Le CPU est souvent proche de la limite allouée de 0,5 processeur ; une saturation contribue probablement à la hausse des délais, sans permettre d’isoler toutes ses causes.

## Limites et améliorations

- Une seule répétition par combinaison, sur des runners GitHub partagés distincts : les variations observées ne démontrent pas une hiérarchie universelle.
- Les API utilisent la même base, les mêmes colonnes et les mêmes données, mais les coûts des runtimes et des mécanismes de persistance diffèrent.
- Laravel conserve la configuration PHP-FPM fournie par l’image et ne prépare pas les caches de configuration/routes. Il s’agit d’une configuration initiale, pas d’un réglage optimal de Laravel.
- Les 30 requêtes de préchauffage ne garantissent pas la stabilisation du compilateur JIT Java.
- nginx dispose de 0,1 CPU supplémentaire ; la mémoire Laravel inclut les deux conteneurs. MySQL et JMeter partagent aussi le runner.
- Le débit du scénario d’écriture compte les requêtes HTTP et non des cycles métier complets.

Pour une comparaison renforcée : répéter au moins 3 fois sur une même machine réservée, alterner les technologies, séparer le générateur de charge, préparer les caches Laravel et régler PHP-FPM, vérifier les index et les pools SQL, puis comparer les médianes et les percentiles à un objectif de latence explicite.

Les fichiers bruts JTL et les échantillons CPU/mémoire complets restent téléchargeables dans les 12 artefacts `mesure-*` de l’exécution, avec une rétention GitHub limitée. Les valeurs agrégées, les métadonnées et les rapports CSV/HTML sont conservés ici. Aucune valeur fictive du support n’est présentée comme mesurée.
