# Évaluation et portes de validation

Évaluer chaque critère **OK / À corriger / Non applicable / Non vérifié**, avec lien vers la preuve et responsable. Un « non vérifié » n'est jamais un OK.

## Avant construction

- L'utilisateur peut expliquer avec ses mots la prochaine étape et les choix qui lui reviennent ; les termes nouveaux ont été définis selon `MODE-GUIDE.md`.
- Les couches utiles (interface, logique, données, hébergement, DNS) sont distinguées ; « non nécessaire » et « à confirmer » sont documentés dans `parcours/SOCLE-TECHNIQUE.md` et les décisions du projet.

- Besoin, utilisateur cible et résultat attendu confirmés.
- Périmètre, exclusions, budget et coûts récurrents visibles.
- Données collectées et responsabilités identifiées.
- Dépendances, licences, accès et risques connus.
- Option minimale et critères d'acceptation formulés.

Pour le mode opératoire des essais navigateur, Playwright et Lighthouse, lire `TESTER-UN-PROJET.md`.

## Avant recette

- Parcours principal, erreurs et cas limites testés.
- Interface web responsive vérifiée par défaut sur une vue téléphone étroite, une vue intermédiaire/tablette et une vue ordinateur large ; aucun système d'exploitation unique n'est imposé.
- Interactions principales utilisables au toucher et au clavier ; lecteurs d'écran vérifiés lorsque pertinents.
- Performance, accessibilité, contenu et référencement vérifiés selon le type de site.
- Aucun secret dans Git, dans le navigateur public ou dans les journaux.
- Autorisation et séparation des données testées si le projet a des comptes.
- Sauvegarde et restauration testées si les données ont de la valeur.
- Pour n8n : cas valide, invalide et événement dupliqué ; comportement d'échec et reprise.
- Pour dashboard : définition, source, fraîcheur et calcul de chaque indicateur vérifiés.
- Écart entre démonstration et production documenté.

## Avant production ou remise

- Tests et résultats relus par la personne responsable du projet ; risques résiduels acceptés explicitement.
- Recette client préparée, sans signature anticipée.
- Comptes, domaine, dépôt, hébergement, base de données et facturation attribués au bon propriétaire.
- Variables d'environnement, sauvegardes, surveillance et contacts d'incident prévus.
- Plan de retour arrière et test après mise en ligne prévus.
- Accord humain explicite pour publication, transmission et coûts supplémentaires.

Utiliser `projet/RECETTE.md` pour les scénarios et `projet/DECISIONS.md` pour les arbitrages. Les seuils chiffrés (temps de chargement, disponibilité, précision d'un indicateur) sont définis par projet ; aucun seuil universel n'est inventé.
