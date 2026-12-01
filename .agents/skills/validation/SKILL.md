---
name: validation
description: Relire un plan avant exécution ou vérifier un lot réalisé après exécution avec preuves, écarts et verdict explicite.
---

# Revue de validation

Appliquer `MODE-GUIDE.md` : situer l’étape, expliquer les mots nouveaux, guider une petite action à la fois et montrer la preuve avant de continuer.

Choisir le mode selon l'état réel, et le nommer dans la réponse.

- **Avant `execution` — revue du plan :** lire profil, brief, plan, décisions et `QUALITE.md`. Contrôler besoin, tâches, critères « Fait quand », dépendances, données, coûts, sécurité et retour arrière. Classer OK / à corriger / non vérifié avec preuve. Conclure « prêt pour décision », « prêt sous conditions » ou « à revoir ». Ce verdict n'est pas l'approbation de la personne responsable du projet ; ne la consigner qu'après sa réponse explicite.
- **Après `execution` — vérification du résultat :** comparer chaque critère du plan au comportement observé. Exécuter ou lire les tests pertinents : cas normal, erreur et accès interdit si applicable ; contrôle visuel pour une interface ; cas invalide et doublon pour n8n ; calcul indépendant pour un dashboard. Marquer OK / à corriger / non vérifié et conserver la preuve dans `projet/PLAN.md`. Un résultat simulé ne prouve pas la production. Conclure « lot validé », « à corriger » ou « non vérifié » ; ne proposer `close` que lorsque les écarts bloquants sont résolus ou acceptés par la personne responsable du projet.

Ne jamais déclencher une publication, un transfert ou un envoi au client par cette seule revue.
