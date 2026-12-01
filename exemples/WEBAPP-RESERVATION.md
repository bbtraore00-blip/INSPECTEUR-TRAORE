# Exemple fictif : réservation associative

## 1. `/start` et brief

**Situation :** nouvelle application. **Public :** membres et responsables d'une association. **But :** réserver une place sans dépassement de capacité. **Succès observable :** une réservation valide occupe une place ; la dernière place ne peut être prise deux fois. **Données :** nom, contact, créneau, état de réservation. Leur durée de conservation et les personnes autorisées restent à décider.

Front-end : liste des créneaux et formulaire. Back-end : contrôle de capacité. Base de données : nécessaire si plusieurs personnes réservent. Authentification des responsables : à définir. Hébergement et domaine : à choisir seulement après prototype et revue des coûts. Un dashboard des places peut être ajouté si les responsables ont besoin d'une vue globale ; il ne fait pas partie du premier lot.

## 2. `/plan` : lot 1

**Résultat :** prototype local avec données fictives.

| Tâche | Fait quand | Preuve attendue |
|---|---|---|
| Décrire les règles | Capacité, annulation et droits sont écrits sans ambiguïté | Brief relu par le responsable |
| Réaliser un parcours | Un membre peut choisir un créneau fictif et recevoir un résultat clair | Démonstration locale |
| Tester les limites | Un créneau complet refuse la réservation ; un rôle non autorisé ne voit pas les données | Scénarios normal, complet, accès interdit |

Avant `/execution`, `/validation` contrôle le plan, les données et le retour arrière. la personne responsable du projet arbitre le choix de service, les comptes et les coûts. Après exécution, la validation compare les résultats aux trois critères ; une simulation locale ne prouve pas la sécurité d'un service en production.

## 3. Lots ultérieurs conditionnels

Lot 2 : persistance et protection des accès, avec sauvegarde et restauration testée. Lot 3 : dashboard des places si demandé ; vérifier les calculs et les droits. Lot 4 : prévisualisation externe puis publication après approbation explicite. Livraison et facturation seulement s'il s'agit d'une mission client. Chaque lot finit par `/close` et peut reprendre avec `/prime`.
