# Méthode adaptable de projet

## Choisir le parcours

Lire `PARCOURS-UNIVERSEL.md` pour le chemin commun. Dans `projet/PROFIL.md`, décrire le résultat attendu, les utilisateurs, les données, les contraintes et le niveau de risque. Sélectionner ensuite un ou plusieurs parcours : `LANDING-PAGE`, `WEBAPP`, `DASHBOARD`, `N8N`, `LIVRAISON-CLIENT`, ou décrire un parcours métier adapté (outil interne, familial, logistique, commerce, éducation, etc.). Si le besoin change, revoir le profil et le plan ; la méthode n'est pas figée.

Le **tronc commun** est court : comprendre le besoin, choisir les parcours utiles, décider du plan, construire par petits lots, vérifier et consigner les décisions. Les phases commerciales, une facture, un MCP, un plugin, un sous-agent, une automatisation ou une livraison à un client sont **conditionnels**. La sécurité minimale et la protection des secrets s'appliquent toujours ; leur profondeur dépend des données et du risque. Lire `GUIDE-PAS-A-PAS.md` pour un exemple complet et `integrations/ACTIVATION-PROGRESSIVE.md` avant d'ajouter un outil.

À la conception, suivre `parcours/SOCLE-TECHNIQUE.md` une question à la fois : front-end (HTML, CSS, JavaScript), back-end si nécessaire, base de données si nécessaire, hébergement de prévisualisation, puis domaine/DNS avant publication. L'assistant explique chaque terme et note les choix de fournisseur dans `projet/DECISIONS.md` après arbitrage de la personne responsable du projet.

## Phases et sorties

Pour chaque lot, suivre : `plan-projet` → `validation` du plan → décision de la personne responsable du projet → `execution` → `validation` du résultat → `close`. `prime` reprend le contexte ; `challenge` est facultatif lorsque le risque le justifie. Inscrire l'étape et la prochaine action dans `projet/STATUT.md`.

| Phase | Question | Sortie vérifiable |
|---|---|---|
| 0. Reprise | Où en est le projet ? | État, décisions, risques, prochaine action |
| 1. Qualification | Quel problème et pour qui ? | Besoin, valeur, critères de succès, inconnues |
| 2. Cadrage commercial, si mission client | Que livre-t-on, à quel prix et à qui appartiennent les comptes ? | Périmètre, exclusions, hypothèses de devis, responsabilités ; facture seulement si nécessaire |
| 3. Conception | Quelle solution minimale répond au besoin ? | Parcours utilisateur, architecture, données, maquette ou exemple |
| 4. Planification | Dans quel ordre construire et contrôler ? | Lots, dépendances, tests, coûts, décisions en attente |
| 5. Réalisation | Chaque lot fonctionne-t-il ? | Changement isolé, preuve de test, documentation actualisée |
| 6. Validation | Est-ce sûr, utile et conforme au brief ? | Rapport `QUALITE.md`, écarts corrigés ou acceptés |
| 7. Recette, si destinataire externe | Le client confirme-t-il les usages convenus ? | Scénarios testés, réserves, accord ou refus documenté |
| 8. Livraison, si transfert prévu | Le destinataire peut-il exploiter et reprendre le projet ? | Guide, accès vérifiés, transfert, coûts récurrents, sauvegarde |
| 9. Maintenance, si exploitation prévue | Qui surveille, corrige et fait évoluer ? | Contrat ou limites, suivi d'incidents, plan d'évolution |

Un petit projet peut fusionner des phases dans une même séance ; les preuves et décisions restent distinctes. Un projet sensible ajoute une revue des menaces, des droits d'accès et des données. Le passage à la production demande toujours une approbation humaine explicite.

## Boucle de réalisation

Pour chaque lot : décrire le comportement attendu et « Fait quand » → observer l'existant → proposer le changement → revoir le plan → obtenir la décision requise → réaliser → tester sur cas normal, erreur et limite → revoir le résultat visuellement si l'interface change → vérifier le résultat → consigner la preuve → demander l'arbitrage si le périmètre évolue.

## Critère d'arrêt

Ne déclarer « terminé » que si le besoin convenu est couvert, les tests pertinents sont passés, les limites sont connues, les coûts sont compris et la personne chargée de l'exploitation peut reprendre le projet. Si une preuve manque, indiquer « non vérifié ».
