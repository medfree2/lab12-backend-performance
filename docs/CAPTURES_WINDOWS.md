# Lab 12 — Six captures Windows après exécution

Lancer les commandes de démarrage du README depuis le dossier du projet. Exécuter un seul lab à la fois pour libérer les ports. Dans Swagger, autoriser localement la clé API, puis fermer la fenêtre d’autorisation avant de capturer. Le fichier `.env`, les mots de passe et les clés ne doivent pas apparaître.

| Fichier | Écran |
| --- | --- |
| `lab12-01.png` | **Services Docker** : PowerShell : docker compose ps après démarrage |
| `lab12-02.png` | **JMeter en exécution** : JMeter avec le plan jmeter/read.jmx ou crud.jmx chargé et la charge démarrée |
| `lab12-03.png` | **Résultat en lecture** : Rapport ou terminal JMeter après une mesure réelle en lecture |
| `lab12-04.png` | **Résultat en écriture** : Rapport ou terminal JMeter après une mesure réelle POST/PUT/DELETE |
| `lab12-05.png` | **Ressources consommées** : PowerShell : docker stats pendant la charge |
| `lab12-06.png` | **Comparaison** : Rapport CSV/HTML fraîchement généré après les mesures locales |

Utiliser `Windows + Maj + S` et enregistrer les images en PNG. Envoyer les six fichiers dans le chat pour les intégrer dans `docs/captures/` et les afficher directement dans le README. Les captures de code ou de pages GitHub ne remplacent pas ces écrans d’exécution.

Pour JMeter sur Windows, télécharger le binaire depuis le site officiel Apache, vérifier son empreinte, disposer de Java puis lancer `bin/jmeter.bat`. Les plans acceptent les propriétés `users`, `duration`, `ramp`, `port` et `api_key`. Ne pas capturer un écran montrant la valeur de `api_key`. Pour utiliser le script de mesure du dépôt, le lancer depuis Git Bash avec `bash` disponible dans le chemin, car la remise à zéro appelle un script shell. Le fichier de propriétés temporaire généré par le script évite de placer la clé dans la ligne de commande. Exécuter ensuite `python scripts/report.py` depuis la racine. Une seule mesure ne permet pas un tableau complet des trois technologies.

Dans Swagger, le bloc cURL généré peut contenir la clé Bearer même lorsque la fenêtre d’autorisation est fermée. Cadrer uniquement le code HTTP et le corps de réponse ; exclure le bloc cURL et les en-têtes d’authentification.
