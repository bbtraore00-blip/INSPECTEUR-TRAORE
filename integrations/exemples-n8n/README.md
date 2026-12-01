# Exemple n8n original et local

`tri-demandes-fictives.json` contient un déclencheur manuel et deux nœuds Code. Il ne contacte aucun service et ne contient aucun identifiant. Les trois sorties attendues sont `valide`, `invalide`, `doublon`. Le dédoublonnage est limité **à une exécution** ; pour plusieurs exécutions, un stockage durable et une règle d'identifiant stable doivent être conçus et approuvés.

1. Lire le JSON et ses permissions.
2. Importer dans un espace n8n de test compatible, sans activer le workflow.
3. Lancer manuellement et observer les trois sorties.
4. Si un nœud manque ou change de comportement, adapter le modèle à la version locale et consigner la preuve.
5. Ajouter une connexion réelle seulement dans un lot séparé avec permissions minimales, gestion des erreurs, données et coûts décidés.

La vérification du dépôt contrôle la syntaxe JSON et la logique JavaScript isolée. Elle ne prouve pas l'import ou l'exécution dans n8n.
