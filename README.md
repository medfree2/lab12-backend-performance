# Lab 12 — Comparaison des performances et architectures backend

## Lancement, configuration et test de l’API

Depuis la racine du dépôt, avec Docker Compose, Python 3 et Node.js 22 disponibles :

```powershell
python scripts/setup.py
docker compose up -d --build --wait --wait-timeout 240
docker compose ps
npm ci
$ligne = Get-Content .env | Where-Object { $_ -like "API_KEY=*" }
$env:API_KEY = $ligne.Substring(8)
npm run test:api
python verification/contrat_http.py
Remove-Item Env:API_KEY
```

Le script de préparation génère le fichier local `.env` sans afficher ses secrets. Spring écoute sur 8080, Express sur 3000 et Laravel sur 8000. Les commandes par technologie, les routes, les erreurs attendues et les captures figurent plus bas. [Rapport du laboratoire](RAPPORT.md).

## Rapport et vérification du contrat

Le [rapport complet de ce laboratoire](RAPPORT.md) explique les choix, les preuves d’exécution et les limites. La [suite HTTP complémentaire](verification/contrat_http.py) vérifie **54 contrôles** sur les trois API démarrées avec MySQL : accès refusés, validation, prix zéro, précision, relecture, PATCH, PUT et suppression. Les rapports JSON/XML sont conservés dans les artefacts de validation, sous `results/contracts/`. **Résultat exécuté : 54 contrôles réussis, aucun échec.** [Rapport JSON](docs/verification-http/resultats.json) · [Rapport XML](docs/verification-http/contrat-http.xml) · [Provenance](docs/verification-http/EXECUTION.md).

## Guide de lecture et livrables

Ce README est le document principal du laboratoire de comparaison. Il décrit les applications, le protocole de charge, les résultats observés, leurs limites et leur reproduction.

| Livrable | Fichiers et preuves |
| --- | --- |
| Trois architectures comparées | [Spring Boot](spring-api/), [Express](express-api/), [Laravel](laravel-api/) |
| Protocole de mesure | [Lecture JMeter](jmeter/read.jmx), [CRUD JMeter](jmeter/crud.jmx), paramètres détaillés ci-dessous |
| Résultats des 24 mesures complètes | [Tableau comparatif](docs/mesures/RAPPORT.md), [données CSV](docs/mesures/comparaison.csv), [rapport HTML](docs/mesures/rapport.html) |
| Analyse et limites | [Interprétation des mesures](docs/mesures/ANALYSE.md) |
| Captures après exécution | [Six rapports JMeter en images ci-dessous](#captures-après-exécution), [provenance](docs/preuves-captures/execution.json) |
| Reproduction | Commandes Docker et JMeter, durées et charges dans les sections suivantes |

## Synthèse et conclusion

La campagne complète comprend **24 mesures et 2 000 431 requêtes sans erreur HTTP**. Express obtient le meilleur débit de lecture aux quatre charges. À 200 utilisateurs en CRUD, Spring atteint 741,11 requêtes/s contre 639,71 pour Express. À cette charge, Laravel présente une latence moyenne supérieure à 3 secondes : l’absence d’erreurs ne suffit donc pas à garantir une réponse rapide.

Ces observations concernent une configuration et une seule répétition par combinaison sur des runners partagés. Elles ne permettent pas de classer universellement les frameworks. L’[analyse critique](docs/mesures/ANALYSE.md) détaille la mémoire, le CPU, les biais de configuration et les améliorations du protocole. Les captures illustrent une campagne distincte de 10 utilisateurs, identifiée dans leur section.

## Objectif

Trois API produit fonctionnellement comparables : Java 21 / Spring Boot 3.5 / JPA, Node.js 22 / Express 5 / mysql2, PHP 8.4 / Laravel 12 / Eloquent. Les trois utilisent MySQL 8.4, la même table et les mêmes données. L’historique des projets précédents est expliqué dans [PROVENANCE.md](docs/PROVENANCE.md).

## Démarrage sous Windows

Installer Docker Desktop avec Docker Compose, Git et Python 3. La virtualisation matérielle doit être active pour Docker Desktop. Les trois runtimes n’ont pas besoin d’être installés sur Windows lorsqu’on utilise les conteneurs.

Dans PowerShell :

```powershell
git clone https://github.com/medfree2/lab12-backend-performance.git
cd lab12-backend-performance
python scripts/setup.py
docker compose up -d --build --wait --wait-timeout 240
docker compose ps
```

Le script crée `.env` avec des valeurs aléatoires pour la base, la clé API et APP_KEY. Il refuse d’écraser un fichier existant et n’affiche pas les secrets. MySQL n’est pas exposé sur un port hôte. Les API écoutent uniquement sur l’interface locale.

| API | Produits | Documentation interactive | Description exportée |
| --- | --- | --- | --- |
| Spring Boot | http://localhost:8080/api/products | http://localhost:8080/swagger-ui/index.html | /v3/api-docs |
| Express | http://localhost:3000/api/products | http://localhost:3000/api-docs | /openapi.json |
| Laravel | http://localhost:8000/api/products | http://localhost:8000/api/documentation | /docs/api-docs.json |

## Contrat HTTP et sécurité

| Méthode | Route | Réponse |
| --- | --- | --- |
| GET | `/api/health` | 200 si la connexion SQL répond |
| GET | `/api/products` | 200, tableau trié par ID |
| POST | `/api/products` | 201, produit créé |
| GET | `/api/products/{id}` | 200 / 404 |
| PUT | `/api/products/{id}` | 200, nom et prix remplacés |
| PATCH | `/api/products/{id}/price` | 200, seul le prix change |
| DELETE | `/api/products/{id}` | 204, corps vide |

Toutes les routes produit demandent `Authorization: Bearer <API_KEY>`. La santé et les interfaces de documentation restent consultables sans clé. Saisir la clé locale dans le bouton d’autorisation Swagger ou dans l’environnement Postman, jamais dans un fichier partagé. Ce mécanisme simple répond à l’exercice du Lab 11 ; il ne remplace pas les rôles et tokens Sanctum du Lab 10.

Corps de création / remplacement :

```json
{"name":"Clavier mécanique","price":79.99}
```

Le nom est obligatoire, limité à 255 caractères, et le prix est positif ou nul avec au maximum deux décimales et 99999999.99. Les erreurs de validation renvoient 400 sous Spring/Express et 422 sous Laravel. Un identifiant absent renvoie 404 ; une clé absente ou invalide renvoie 401. Les requêtes SQL sont paramétrées et les messages d’erreur ne révèlent pas la connexion SQL.

## Documentation OpenAPI

`openapi/openapi.yaml` décrit les six opérations produit, leurs corps, schémas, codes de réponse et le mécanisme Bearer. Le contenu JSON des fichiers `.yaml` est du YAML 1.2 valide. Springdoc génère aussi sa description depuis les annotations Java. Express intègre swagger-jsdoc et swagger-ui-express. Laravel utilise L5-Swagger et les attributs OpenAPI des contrôleurs ; le fichier généré est conservé dans `openapi/laravel-generated.json`.

```powershell
npm ci
node scripts/validate-openapi.cjs
```

Les fichiers peuvent être importés dans Postman avec « Importer ». Les collections prêtes à l’emploi figurent dans `postman/` avec un environnement par backend. Renseigner localement `API_KEY` à partir du `.env`. La création enregistre automatiquement l’identifiant réutilisé par les requêtes suivantes.

## Tests

Java : `mvn -B -f spring-api/pom.xml verify`.  
Express : `npm ci --prefix express-api`, puis `npm run lint --prefix express-api` et `npm test --prefix express-api`.  
Laravel : `composer install --working-dir=laravel-api`, copier son `.env.example` vers `.env`, puis depuis `laravel-api`, `php artisan key:generate` et `php artisan test`.

Pour Newman, Node.js 22 est requis sur le poste de lancement. Les API doivent déjà tourner. Sous PowerShell :

```powershell
npm ci
$ligne = Get-Content .env | Where-Object { $_ -like "API_KEY=*" }
$env:API_KEY = $ligne.Substring(8)
npm run test:api
Remove-Item Env:API_KEY
```

Newman vérifie santé, refus sans clé, création, liste, consultation, remplacement, modification de prix, suppression et 404 après suppression. Il produit des rapports HTML et JSON dans `results/newman`. La clé est masquée dans les rapports sauvegardés. Le script `scripts/smoke.py` ajoute 18 requêtes HTTP réelles et conserve les réponses sans en-têtes sensibles.

## Docker et diagnostics

Les Dockerfiles utilisent plusieurs étapes, ne copient pas `.env`, les dépendances de développement ni les caches locaux. Spring et Express tournent sans utilisateur root. Laravel sépare FPM et nginx dans deux conteneurs ; la limite mémoire cumulée est de 512 MiB. Les trois API ont des contrôles de santé qui interrogent la base. Les données initiales sont créées par MySQL, pas pendant le build d’image.

```powershell
docker compose logs spring-api
docker compose logs laravel-php laravel-api
docker image ls
docker compose down
```

Les volumes sont conservés par `down`. La suppression volontaire du volume de test avec `down -v` remet le laboratoire à zéro. Ne pas connecter les scripts de mesure ou les tests à une base personnelle. La taille réelle des images est à lire dans `results/images.txt` ; la livraison ne prétend pas atteindre arbitrairement 100 ou 120 Mo.

## Vérification automatique et preuves

Le workflow **Validation complète** exécute les tests des trois langages, puis construit et démarre le Compose réel. Il vérifie les endpoints, lance Newman et conserve les rapports, journaux Docker et tailles des images comme artefacts GitHub Actions. La suite Laravel est rejouée sur un service MySQL de test distinct.

Les preuves d’exécution et les captures sont incluses dans `docs/` et accessibles par les liens de ce README. Les exécutions reproductibles sont également disponibles dans l’onglet Actions.

## Références

- [Consignes du Lab 12](https://mliaedu.toubkalit.com/student/courses/53/labs/513)
- [Lab 11 : base documentaire et conteneurisation](https://mliaedu.toubkalit.com/student/courses/53/labs/512)
- [Springdoc](https://springdoc.org/)
- [L5-Swagger](https://github.com/DarkaOnLine/L5-Swagger)
- [Démarrage et santé Docker Compose](https://docs.docker.com/compose/how-tos/startup-order/)
- [Newman](https://github.com/postmanlabs/newman)

## Protocole JMeter et résultats

Les plans complets sont `jmeter/read.jmx` et `jmeter/crud.jmx`. Ils sont paramétrés par nombre d’utilisateurs, durée, montée progressive, port et clé API. Le scénario CRUD crée un identifiant distinct par thread, le réutilise en PUT puis le supprime. Aucune suppression concurrente d’un identifiant fixe n’est utilisée.

| Utilisateurs | Montée progressive | Durée par scénario |
| ---: | ---: | ---: |
| 10 | 5 s | 60 s |
| 50 | 10 s | 120 s |
| 100 | 15 s | 180 s |
| 200 | 20 s | 240 s |

Le workflow **Mesures JMeter** exécute les 24 couples API / charge / scénario avec les durées complètes sur le premier push. Une exécution manuelle peut choisir le profil court pour vérifier rapidement le protocole. Chaque combinaison est isolée sur un runner, chaque scénario remet à zéro le jeu de test et effectue 30 requêtes de préchauffage. La concurrence de jobs est limitée à 12.

Sous Linux ou Git Bash, depuis la racine et avec `.env` chargé :

```bash
set -a; source .env; set +a
JMETER=$(bash scripts/install-jmeter.sh)
python3 scripts/benchmark.py --framework spring --users 10 --jmeter "$JMETER"
python3 scripts/report.py
```

Le script vérifie l’empreinte officielle SHA-512 de JMeter 5.6.3. Les fichiers bruts JTL, traces, métriques CPU/mémoire et métadonnées du runner sont conservés dans les artefacts de chaque job. `scripts/report.py` produit CSV, HTML et un rapport Markdown à partir des mesures réelles, sans résultats fictifs. Les erreurs HTTP font échouer le job mais restent enregistrées et visibles.

Pour réinitialiser volontairement le jeu dédié : `CONFIRM_RESET=products_db bash scripts/reset_db.sh`. L’identifiant de base est contrôlé avant toute réinitialisation.

### Interprétation

Comparer les mêmes opérations, données, limites et durées. Le débit CRUD compte les requêtes HTTP (POST, PUT, DELETE), pas les commandes métier. Spring utilise Hikari, Express un pool mysql2, tous deux limités à 10 connexions ; PHP-FPM utilise un modèle par requête. Laravel totalise FPM et nginx ; nginx dispose de 0.1 CPU supplémentaire, ce biais est indiqué dans le rapport. Les mesures CPU/mémoire sont échantillonnées. Une unique répétition ne suffit pas pour conclure à une supériorité générale : répéter au moins 3 fois sur une machine identique en alternant les frameworks. Les valeurs du tableau fictif du support ne sont jamais recopiées comme résultats.

[Consignes du Lab 12](https://mliaedu.toubkalit.com/student/courses/53/labs/513).

## Résultats vérifiés

Les **24 mesures complètes** totalisent **2 000 431 requêtes sans erreur HTTP**. Consulter le [tableau comparatif](docs/mesures/RAPPORT.md), le [CSV](docs/mesures/comparaison.csv), le [rapport HTML](docs/mesures/rapport.html) et l’[analyse critique](docs/mesures/ANALYSE.md). Les profils durent 60, 120, 180 et 240 secondes par scénario.

## Captures après exécution

Les 6 captures ci-dessous proviennent des applications ou des rapports réellement exécutés, dans Docker sur un runner Linux avec Chromium.

[Exécution source](https://github.com/medfree2/lab12-backend-performance/actions/runs/47202989058) · commit `0979a3063f335bdd906e9fb5bc86b3ef4ed9ae80` · [provenance et empreintes](docs/preuves-captures/execution.json).

Ces captures concernent les mesures de 10 utilisateurs pendant 60 secondes par scénario de l’[exécution source](https://github.com/medfree2/lab12-backend-performance/actions/runs/47201114784), distinctes de la campagne complète de 24 mesures documentée plus haut. Les rapports sont régénérés à partir des JTL bruts conservés. Seuls les libellés contenant un identifiant sont regroupés sous `/api/products/{id}` ; les temps, statuts et nombres de requêtes restent inchangés. Les [métadonnées et mesures](docs/preuves-captures/mesures) permettent de vérifier cette provenance.

### Spring Boot : rapport JMeter de lecture

![Spring Boot : rapport JMeter de lecture](docs/captures/lab12-03.jpg)

### Spring Boot : rapport JMeter CRUD

![Spring Boot : rapport JMeter CRUD](docs/captures/lab12-04.jpg)

### Express : rapport JMeter de lecture

![Express : rapport JMeter de lecture](docs/captures/lab12-05.jpg)

### Express : rapport JMeter CRUD

![Express : rapport JMeter CRUD](docs/captures/lab12-06.jpg)

### Laravel : rapport JMeter de lecture

![Laravel : rapport JMeter de lecture](docs/captures/lab12-01.jpg)

### Laravel : rapport JMeter CRUD

![Laravel : rapport JMeter CRUD](docs/captures/lab12-02.jpg)

