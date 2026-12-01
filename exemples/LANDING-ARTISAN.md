# Exemple fictif : page d'un artisan

## 1. `/start` et brief

**Situation :** nouveau projet. **Public :** particuliers de la région. **But :** obtenir une demande de devis par téléphone. **Succès observable :** un visiteur comprend en quelques secondes les services, la zone couverte et l'action à faire. **Inconnues :** texte exact, photos autorisées, numéro public, éventuel client payeur.

La première version contient une seule page avec titre, trois services, zone, témoignages vérifiés si fournis et bouton d'appel. Front-end HTML/CSS ; JavaScript, back-end et base de données **non nécessaires pour ce premier lot**. Hébergement de prévisualisation local ; domaine et DNS plus tard si publication approuvée. Facture, dashboard et livraison client restent inactifs tant qu'aucune mission ne les requiert.

## 2. `/plan` : lot 1

**Résultat :** maquette navigable avec contenu provisoire explicitement signalé.

| Tâche | Fait quand | Preuve attendue |
|---|---|---|
| Préparer contenu | Les textes et images ont une source et un statut de validation | Liste des contenus et autorisations |
| Construire la page | Les trois services et le contact sont lisibles sur téléphone et ordinateur | Captures de deux tailles d'écran |
| Contrôler l'accès | Le bouton d'appel fonctionne et le clavier atteint tous les liens | Essai au clavier et sur mobile |

`/validation` relit le plan avant décision. la personne responsable du projet valide le contenu réel et le lot avant `/execution`. Après réalisation, `/validation` vérifie les preuves ; les essais non lancés restent « non vérifié ».

## 3. Suite conditionnelle

Un formulaire ajouterait traitement des données, anti-spam et test d'envoi fictif. Des statistiques demandent un indicateur utile et un choix de confidentialité. Une mise en ligne requiert hébergeur, domaine, DNS, coûts et accord humain. Une mission client ajoute devis, recette, transfert et éventuellement facture selon le contrat. `/close` note ce qui est fait et le prochain lot ; `/prime` retrouve l'état à la séance suivante.
