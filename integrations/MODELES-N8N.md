# Utiliser des modèles n8n

Le cours 5.2 montre l'intérêt des modèles pour démarrer un workflow. Ce framework ne redistribue aucun modèle privé Noésia. Pour chaque projet, chercher un modèle autorisé dans la bibliothèque à laquelle la personne responsable du projet a accès ou dans une source publique officielle, puis noter lien, licence, version et date. Adapter le flux au besoin réel ; vérifier nœuds obsolètes, permissions, données transmises, coûts et gestion des doublons.

Avant import, garder une copie du JSON **sans identifiants** et un dessin du flux. Après import, tester dans un environnement non productif les entrées valides, invalides et répétées, puis la panne d'un service. Documenter le propriétaire du workflow et des comptes avant remise au client.

## Trois plans de modèles originaux

| Cas | Déclencheur → étapes → sortie | Contrôle décisif |
|---|---|---|
| Demande commerciale | Formulaire → validation → dédoublonnage → notification au responsable | Une requête répétée ne crée pas deux dossiers ; données transmises minimisées |
| Production de document | Demande autorisée → contrôle des champs → génération → stockage → lien de consultation | Erreur de génération signalée ; accès au document réservé au bon utilisateur |
| Alerte de santé | Contrôle périodique → comparaison à un seuil → alerte → journal d'incident | Éviter les alertes répétées et les informations sensibles dans le message |

Ces trois plans ne sont pas des JSON importables. Un [quatrième exemple original importable](exemples-n8n/README.md) montre un tri local de données fictives. Vérifier sa compatibilité avec la version n8n du projet avant usage. Tout JSON connecté à des services réels doit être adapté, puis testé avant activation.
