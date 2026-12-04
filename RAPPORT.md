# Rapport du Lab 12 — Comparaison des architectures et performances

## Question étudiée

Comment le comportement de Spring Boot, Express et Laravel varie-t-il pour une même API produit, selon la charge et selon le scénario lecture ou CRUD ? La mesure compare des configurations précises, pas la valeur générale d’un langage.

## Méthode reproductible

Les trois API utilisent les mêmes données MySQL, le même contrat HTTP et des limites Docker documentées. Deux plans JMeter sont fournis : [lecture](jmeter/read.jmx) et [CRUD](jmeter/crud.jmx). Chaque thread crée son identifiant pour éviter une suppression concurrente artificielle d’un produit fixe.

| Utilisateurs | Montée progressive | Durée de chaque scénario |
| ---: | ---: | ---: |
| 10 | 5 s | 60 s |
| 50 | 10 s | 120 s |
| 100 | 15 s | 180 s |
| 200 | 20 s | 240 s |

La campagne comprend 3 API × 4 charges × 2 scénarios = **24 mesures**. Trente requêtes préchauffent chaque API. Les données de test sont remises à zéro avant chaque mesure ; ne jamais utiliser une base de production.

Avant toute comparaison, la suite [contrat HTTP](verification/contrat_http.py) contrôle 54 comportements sur les applications démarrées : authentification, validation, CRUD et contenu des réponses. Elle réduit le risque de comparer une application incorrecte à une application correcte.

## Résultats réels et analyse

Les [24 lignes du rapport](docs/mesures/RAPPORT.md), le [CSV](docs/mesures/comparaison.csv) et l’[analyse critique](docs/mesures/ANALYSE.md) conservent les résultats de la campagne exécutée : **2 000 431 requêtes, aucune erreur HTTP**.

| Scénario à 200 utilisateurs | Spring Boot | Express | Laravel |
| --- | ---: | ---: | ---: |
| Lecture, requêtes/s | 954,09 | 1137,17 | 60,00 |
| Lecture, P95 en ms | 705 | 215 | 3407 |
| CRUD, requêtes/s | 741,11 | 639,71 | 52,29 |
| CRUD, P95 en ms | 711 | 641 | 3986 |

Express domine le débit de lecture observé. En CRUD à 200 utilisateurs, Spring traite davantage de requêtes qu’Express, tout en ayant un P95 un peu supérieur. Laravel répond sans erreur mais sa latence de plusieurs secondes peut être incompatible avec l’attente utilisateur. Le débit et la latence sont donc à interpréter ensemble.

La mémoire Spring observée est plus élevée, environ 248 à 372 Mio, contre 38 à 56 Mio pour Express et 45 à 57 Mio pour Laravel avec nginx. Ces échantillons ne sont pas une mesure continue des pics.

## Explication des architectures

| Technologie | Exécution et persistance | Conséquence à examiner |
| --- | --- | --- |
| Spring Boot | JVM, traitement par threads, JPA et pool Hikari | Coût mémoire, préchauffage JIT et contention du pool |
| Express | Boucle événementielle, SQL asynchrone et pool mysql2 | Attente des entrées/sorties et travail CPU qui bloque la boucle |
| Laravel | PHP-FPM par requête, Eloquent, nginx frontal | Nombre de processus FPM, caches et coût du cycle de requête |

Ces mécanismes suggèrent des pistes d’explication ; les mesures seules n’isolent pas leur causalité. Les pools Spring et Express sont limités à 10 connexions. Laravel reçoit un budget CPU supplémentaire pour nginx, signalé dans le protocole.

## Limites et suite de l’étude

Une seule répétition par combinaison sur des runners partagés ne permet pas de quantifier la variabilité ni d’affirmer une supériorité universelle. Les caches Laravel ne sont pas préparés et 30 requêtes ne garantissent pas un JIT stabilisé. Le générateur et les services partagent des ressources.

Pour renforcer l’étude : machine réservée, générateur séparé, au moins 3 répétitions, ordre des technologies alterné, caches Laravel et PHP-FPM réglés, comparaison des médianes et P95 avec un objectif de service. Une moyenne seule masque les requêtes lentes.

## Livrables et vérification

Le [README](README.md) fournit les commandes Docker/JMeter et les six captures. Ces captures correspondent à la campagne distincte de 10 utilisateurs décrite par leur provenance ; elles ne remplacent pas les 24 mesures complètes. Les artefacts JTL bruts ont une rétention limitée dans GitHub Actions ; les agrégats restent versionnés.

Le rapport de la nouvelle suite HTTP est produit dans `results/contracts/` par la validation complète. Il faut consulter son exécution avant d’annoncer les 54 contrôles réussis.
