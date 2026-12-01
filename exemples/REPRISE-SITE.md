# Exemple fictif : reprendre un site existant

## 1. `/start` et inventaire

**Situation :** une PME possède un site déjà en ligne. **But :** corriger le formulaire de contact sans dégrader les autres pages. **Premier geste :** ouvrir une copie de travail, relever l'arborescence, les instructions, la branche, les tests, l'hébergement, le domaine et les comptes propriétaires sans lire de secrets. Le comportement actuel et les sauvegardes sont « non vérifiés » tant qu'aucune preuve n'est disponible.

Si `CLAUDE.md` manque dans Claude Code, utiliser son `/init` natif sur la copie, puis relire les propositions et y inscrire le but réel du produit. Pour un autre assistant, utiliser le Skill `init` pour `AGENTS.md` sans écraser les règles existantes. `/prime` résume ensuite l'état et les inconnues dans `projet/STATUT.md`.

## 2. Brief et `/plan` : lot 1

**Succès observable :** une demande fictive valide arrive au bon endroit une fois ; un formulaire invalide montre une erreur claire ; aucune régression visible sur les pages principales.

| Tâche | Fait quand | Preuve attendue |
|---|---|---|
| Établir l'état initial | Le parcours existant et l'erreur sont reproduits sur une copie | Capture et étapes de reproduction |
| Corriger un seul défaut | La demande valide et le refus invalide fonctionnent | Tests ciblés et démonstration |
| Contrôler les pages clés | Aucun changement indésirable n'est observé sur mobile et bureau | Comparaison avant/après |

`/validation` examine le plan, la protection des données et le retour arrière. la personne responsable du projet autorise le lot avant `/execution`. La validation après exécution consigne les preuves et les limites ; un test local n'autorise pas seul un déploiement.

## 3. Décisions plus tard

Une refonte globale, un nouvel hébergeur, un changement DNS, un dashboard ou une automatisation n'entrent pas dans la correction initiale. Les coûts, accès et risques sont présentés avant arbitrage. Si la PME est cliente, recette, transfert et facturation suivent le contrat réel. `/close` prépare le prochain lot ; `/prime` permet la reprise.
