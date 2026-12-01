# Reprendre un projet existant

Le point de départ peut être un dépôt GitHub, un dossier local, un export de POC/MVP, une URL, des captures ou de la documentation. **Cloner un dépôt** récupère le code accessible ; **étudier une URL** révèle seulement ce que l’interface expose. Demander qui possède l’application et quels éléments peuvent être réutilisés. Garder le framework et le projet source dans deux dossiers séparés pendant l’inventaire ; préparer ensuite un plan d’intégration sans écraser les fichiers du projet.

1. Identifier propriétaire du code, des comptes, des données et des sauvegardes ; confirmer les droits d'accès.
2. Faire un état des lieux en lecture seule : structure, versions, dépendances, déploiement, tests, coûts, incidents et tâches ouvertes.
   Si le projet ne contient pas de `CLAUDE.md`, utiliser `/init` **dans Claude Code** à la racine après cet inventaire. La commande native crée une première description technique du projet. Relire le fichier, compléter le but du produit, le public, les usages et les consignes récurrentes ; vérifier les commandes de test avant de les y inscrire. Dans Codex ou OpenCode, appliquer le Skill `init` pour préparer `AGENTS.md` et, si Claude Code sera utilisé, un adaptateur `CLAUDE.md`. Si les fichiers existent déjà, les améliorer sans les écraser.
3. Reproduire un parcours principal dans un environnement de test ; distinguer fonctionnement observé et supposé.
4. Cartographier données, intégrations et risques de migration. Préparer sauvegarde et retour arrière avant toute modification.
5. Reconstituer `projet/PROFIL.md` et `projet/DECISIONS.md` avec les inconnues explicitement marquées.
6. Prioriser correction urgente, stabilisation et évolution. Faire confirmer le périmètre et le coût avant un changement.

Ne pas remplacer une application entière simplement parce qu'elle est ancienne. Comparer réparation, mise à jour progressive et refonte selon preuve, risque et coût.
