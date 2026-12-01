---
name: execution
description: Réaliser un lot d'un plan approuvé en conservant les fichiers existants, avec tests et preuves, puis signaler les écarts.
---

# Exécution contrôlée

Appliquer `MODE-GUIDE.md` : situer l’étape, expliquer les mots nouveaux, guider une petite action à la fois et montrer la preuve avant de continuer.

Vérifier que le lot et les décisions nécessaires sont approuvés dans `projet/PLAN.md` ou dans la conversation actuelle. Inspecter l'état réel du projet et garder un chemin de retour. Réaliser une tâche à la fois ; cocher une tâche seulement après le critère « Fait quand » et sa preuve. Tester le comportement normal, l'erreur et les cas limites pertinents ; vérifier visuellement si l'interface change. En cas d'écart qui touche périmètre, données, sécurité, coût ou comportement, arrêter la partie dépendante et proposer un arbitrage. Ne pas déployer en production, acheter, transférer ou envoyer au client sans accord explicite propre à cette action. Mettre à jour le plan et `projet/STATUT.md`, puis proposer `validation` en mode « après exécution ».
