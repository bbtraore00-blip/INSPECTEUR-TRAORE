# Parcours application web

## But

Construire un parcours utilisateur utile, testable et maintenable. Le choix d'une base de données, d'une connexion ou d'une API découle du besoin et du risque.

## Cadrage

Suivre `SOCLE-TECHNIQUE.md` pour distinguer front-end, back-end/API, base de données, hébergement et DNS. Pour une reprise, commencer par la pile déjà en place.

- Utilisateurs, rôles et tâches ; données créées, lues, modifiées ou supprimées.
- Version minimale utile, limites explicites et critères de succès.
- Propriétaire des comptes, données et coûts ; export et suppression nécessaires.
- Menaces pertinentes : exposition publique, accès non autorisé, erreurs d'intégration, perte de données.

## Réalisation par lots

Pour chaque fonctionnalité, décrire le scénario normal, les refus et les erreurs. Construire une tranche verticale utilisable ; tester interface, serveur et données lorsque ces couches existent. Utiliser des données fictives. Conserver un chemin de retour arrière avant une migration.

## Contrôles renforcés

- Rôles et autorisations testés avec comptes distincts ; accès interdit réellement refusé.
- Validation des entrées côté approprié, messages d'erreur sûrs et journaux sans secrets.
- Sauvegarde/restauration, export et conservation des données si nécessaires.
- Dépendances, licences et coûts des API inventoriés.
- Parcours de bout en bout sur un environnement de test ; ne pas appeler un test mock une preuve de production.
- Observabilité minimale : santé, erreur, contact d'incident et seuils décidés.

Le dashboard, n8n et l'IA sont des modules optionnels. Appliquer leurs parcours seulement si le besoin le justifie.
