# Actualiser sans casser le framework

Avant chaque nouveau projet et avant une livraison importante :

1. Relire les changements des outils réellement utilisés : Claude Code, Codex, OpenCode, OpenChamber, hébergeur, n8n et plugins.
2. Partir des liens de `SOURCES.md`, notamment `llms.txt` pour Anthropic. Noter date, version, lien et changement constaté.
3. Classer chaque changement : documentation seule, adaptation de commande, sécurité, coût, incompatibilité ou fonctionnalité expérimentale.
4. Tester l'adaptateur concerné sur un projet fictif ou une copie isolée. Ne pas appliquer directement une recommandation nouvelle à un projet client.
5. Consigner la décision dans `projet/DECISIONS.md`, mettre à jour seulement les fichiers concernés et garder une marche arrière.

Les fonctionnalités signalées comme expérimentales ne deviennent pas des dépendances du socle. Une nouvelle version du kit public ne remplace pas silencieusement les règles, la mémoire ou les adaptations personnelles.
