# Un projet de A à Z avec un assistant IA

Ce chemin sert à créer ou reprendre un site, une application web, un outil interne, une application familiale, un tableau de bord ou une automatisation. Il fonctionne avec tout modèle capable de lire les fichiers du projet et d'utiliser les outils disponibles. Les commandes sont des raccourcis : si elles manquent, demander à l'assistant de lire le Skill correspondant.

## La règle simple

À chaque échange, l'assistant affiche **où nous en sommes**, **le seul prochain pas**, **ce qu'il fera**, **ce que la personne doit décider**, puis **la preuve obtenue**. Il ne repose pas une question dont la réponse figure déjà dans `projet/PROFIL.md`, `projet/DECISIONS.md` ou `projet/STATUT.md`. Il choisit un chemin proportionné : court pour une page, plus détaillé pour des comptes, données sensibles, paiements ou intégrations.

| Moment | Dire à l'assistant | Résultat observable | Intervention humaine |
|---|---|---|---|
| Entrer | « Lis `AGENTS.md` et applique `start`. Dis-moi une seule prochaine action. » | Projet neuf, existant ou repris identifié. | Confirmer le but si inconnu. |
| Comprendre | « Aide-moi à remplir le profil et le brief en français simple. » | Public, usage, données, résultat et exclusions écrits. | Répondre aux seules questions manquantes. |
| Concevoir | « Propose les parcours utiles et explique les choix techniques. » | Interface, logique, stockage et connexions classés utile / inutile / à confirmer. | Arbitrer les choix qui changent le coût, les données, la confidentialité ou le comportement. |
| Planifier | « Prépare un seul lot et applique `validation` au plan. » | `PLAN.md` avec tâches, « Fait quand », preuve, risques. | Approuver le lot avant construction. |
| Réaliser | « Applique `execution` au lot approuvé, puis montre le résultat. » | Changement local limité et journal des actions. | Saisir les secrets et donner les permissions nécessaires. |
| Vérifier | « Applique `validation` au résultat réel. » | Tests pertinents, captures ou rapports, erreurs corrigées ou état non vérifié. | Examiner le résultat et les limites. |
| Reprendre | « Applique `close`, puis `prime` à la séance suivante. » | État, décisions et prochaine action à jour. | Décider du lot suivant. |
| Livrer, si prévu | « Prépare la recette, les accès, le guide et le transfert. » | Livrable exploitable et accord explicite avant production ou envoi. | Valider publication et transmission. |

Pour un **projet existant**, commencer par l'inventaire et `init` si les instructions manquent ; ne jamais recopier le modèle sur le code existant. Pour une **idée floue**, `brainstorm` aide avant le plan. Pour une **évolution**, `prime` puis `evoluer` créent le prochain lot sans recommencer le projet.

## Choisir les couches sans les imposer

- **Front-end** : ce que la personne voit et utilise. Une page simple peut être HTML/CSS, avec JavaScript seulement si une interaction l'exige. Le design se vérifie en vrai sur les écrans pertinents.
- **Back-end** : logique exécutée côté serveur, utile pour des comptes, règles privées, paiements ou opérations protégées.
- **Base de données** : conserve des informations entre les visites ; choisir propriété, accès, sauvegardes et durée de conservation si nécessaire.
- **Hébergement et DNS** : rendre le service accessible et relier un domaine ; seulement avant une publication décidée.
- **Automatisation et MCP** : connecter des services lorsqu'un échange de données ou une tâche répétitive le justifie. n8n n'est qu'une option.
- **Agents, sous-agents, Skills et plugins** : spécialiser le travail lorsque cela apporte une compétence ou un gain réel. Vérifier capacités natives, source, permissions, coût et résultat avant activation.

Le choix d'un modèle ou fournisseur (Anthropic, OpenAI, Gemini, DeepSeek, Qwen, Mistral, Grok ou autre) ne change pas ce chemin. Il peut modifier les commandes, l'accès aux outils, les coûts et les limites : vérifier ces points dans l'environnement réel, puis utiliser le langage naturel comme solution de repli. Aucune équivalence de fonctionnalités entre fournisseurs n'est présumée.

## Quatre exemples de routage

| Besoin | Couches typiques à examiner | Étapes souvent inutiles |
|---|---|---|
| Page de présentation | Contenu, design, front-end, prévisualisation, hébergement et domaine si publication. | Base, comptes, n8n, facturation si projet personnel. |
| Application familiale privée | Profils, authentification, règles d'accès, données sensibles, tests et sauvegardes. | Livraison client et facture. |
| Outil interne de logistique | Flux métier, rôles, données, intégrations, tableau de bord si décision utile, reprise d'incident. | SEO public, domaine commercial si réseau interne. |
| Automatisation | Déclencheur, source, destinataire, doublons, erreurs, droits et coût d'exécution. | Interface web et hébergement si aucun écran n'est demandé. |

Lire `QUALITE.md` pour choisir les vérifications ; une rubrique non applicable est marquée comme telle avec une raison. Le dossier `integrations/` explique l'activation progressive, et `COMPATIBILITE.md` rappelle les différences entre assistants.

## Déclencheurs des briques

| Indice observé | Brique à examiner | Première preuve légère |
|---|---|---|
| Interface visible | Design responsive par défaut, clavier, tactile et parcours principal | Vérifier les vues étroite, tablette et large ; interaction réelle sur les contrôles principaux |
| Comptes ou données personnelles | Authentification, permissions, sécurité renforcée, conservation | Test d’accès autorisé et refusé |
| Données à conserver | Base, sauvegarde et restauration | Essai avec données fictives et restauration |
| Action externe répétitive | Automatisation, MCP ou API | Cas valide, invalide et doublon |
| Service à rendre accessible | Hébergement, domaine et DNS | Prévisualisation vérifiée avant publication |
| Travail indépendant important | Agent ou sous-agent de revue | Retour avec preuve et périmètre clair |

Pour chaque brique, vérifier la capacité déjà présente, choisir une option proportionnée, activer au moment du lot concerné et consigner « non nécessaire » si elle ne sert pas le projet.
