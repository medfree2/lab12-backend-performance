# Comparaison des architectures

| Aspect | Spring Boot | Express.js | Laravel |
| --- | --- | --- | --- |
| Modèle de concurrence | Threads Java et pool JDBC Hikari | Boucle événementielle, opérations SQL asynchrones | Processus PHP-FPM derrière nginx |
| Accès aux données du lab | Repository Spring Data JPA | Requêtes mysql2 paramétrées | Modèle Eloquent |
| Validation | DTO et contraintes Jakarta | Validation explicite du corps JSON | Règles de validation Laravel |
| Documentation | Springdoc et annotations | YAML + swagger-jsdoc + Swagger UI | Attributs OpenAPI + L5-Swagger |
| Tests | JUnit et MockMvc | node:test et Supertest | PHPUnit et tests HTTP Laravel |
| Maintenance | Types vérifiés à la compilation, conventions Spring | Faible structure imposée, discipline de modularisation nécessaire | Conventions MVC et outils Artisan intégrés |
| Point d’attention | Temps de démarrage, préchauffage JVM et mémoire | Éviter les traitements CPU bloquants sur la boucle principale | Dimensionner le nombre de workers FPM et leurs connexions SQL |

Les trois implémentations du banc sont volontairement simples : pas de cache applicatif, pas de relation chargée par requêtes supplémentaires, mêmes colonnes et même tri. Le test ne permet pas de généraliser à des calculs CPU intensifs, à de grandes listes ou à des architectures distribuées. Les observations chiffrées sont uniquement celles du rapport issu des JTL ; aucune conclusion universelle ne découle des tableaux du support.
