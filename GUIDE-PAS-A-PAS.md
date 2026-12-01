# Utiliser le framework du début à la fin

**Point d'entrée court :** [COMMENCER-ICI.md](COMMENCER-ICI.md). **Exemple rempli :** [la page de l'artisan](exemples/LANDING-ARTISAN.md). Ce guide développe les gestes lorsque tu souhaites plus de détails.

Le chemin utilisable pour **tous** les projets est dans [PARCOURS-UNIVERSEL.md](PARCOURS-UNIVERSEL.md). Ce guide montre ensuite **un exemple** : créer une landing page pour un artisan. Une landing page est une page qui présente une offre et invite le visiteur à agir. Adapte ou retire chaque branche selon le projet. La liste d'étapes n'est pas un formulaire à remplir intégralement.

## Avant de commencer : la règle de choix

Pour chaque étape ou outil, demande : « Quel besoin concret cette étape résout-elle dans ce projet ? » Si la réponse manque, note « non nécessaire pour l'instant ». Un projet personnel sans client ne demande ni devis, ni facture, ni recette client. Un site statique sans données privées n'a généralement pas besoin de base de données ou de MCP. Les règles de confidentialité, de secrets et de vérification restent applicables.

## 1. Créer un projet neuf

Depuis le dossier du framework, lancer `python3 scripts/nouveau_projet.py /chemin/vers/mon-projet`. Le dossier cible doit être neuf : le script refuse d'écraser un projet existant. Il prépare une mémoire et des fiches vierges. Conserver le dossier maître comme modèle.

## 2. Ouvrir le dossier dans l'assistant choisi

Ouvrir **le dossier créé**, dans Claude Code, Codex, OpenCode ou OpenChamber. Lancer le Skill `start` (`/start` dans Claude Code ou OpenCode, `$start` ou le sélecteur de Skills dans Codex), puis vérifier qu'il reconnaît la copie neuve et propose le profil. Si le Skill n'est pas détecté, demander : « Lis `AGENTS.md` et `DEMARRAGE.md`. Explique-moi en français simple ce que je dois remplir pour créer une landing page. » `CLAUDE.md` relaie les règles pour Claude Code. Une commande peut changer de nom selon l'assistant ; `COMPATIBILITE.md` indique les vérifications à faire.

## 3. Décrire le projet avant de construire

Remplir `projet/PROFIL.md` avec l'aide de l'assistant : public visé, résultat attendu, contenu, action demandée au visiteur, données collectées, budget, délais et inconnues. Pour l'artisan : « Présenter ses services et recevoir une demande de contact ». L'assistant peut proposer ; la personne responsable du projet décide. Noter les décisions dans `projet/DECISIONS.md`.

## 4. Choisir le parcours et les outils

Lire `parcours/LANDING-PAGE.md`. Ajouter un autre parcours seulement s'il sert le besoin : `DASHBOARD` pour suivre des indicateurs, `N8N` pour automatiser une tâche, `WEBAPP` pour des comptes ou fonctions interactives, `LIVRAISON-CLIENT` pour un transfert au client. Les Skills fournis sont disponibles dans le dossier, mais leur découverte doit être vérifiée dans l'assistant. Aucun MCP, plugin ou outil externe n'est installé automatiquement. Lire `integrations/ACTIVATION-PROGRESSIVE.md` avant toute activation.

Lire ensuite `parcours/SOCLE-TECHNIQUE.md` avec l'assistant : comprendre HTML/CSS/JavaScript et le front-end, décider si un back-end et une base sont nécessaires, comparer l'hébergement, puis préparer le domaine/DNS. Répondre à une question à la fois ; un mot inconnu doit être expliqué avant de décider.

## 5. Préparer un plan vérifiable

Utiliser `plan-projet` pour écrire **un seul lot actif** dans `projet/PLAN.md`. Inscrire « Fait quand » et la preuve attendue. `validation` relit ce plan avant la décision de la personne responsable du projet ; `challenge` est facultatif pour un lot complexe.

Demander `brainstorm` pour explorer, `architect` si plusieurs composants doivent être reliés, puis un plan en petits lots. Appliquer `validation` : chaque lot doit préciser le résultat attendu, la vérification, les risques et les décisions encore ouvertes. Si le plan change le coût, les données, la sécurité ou le périmètre, la personne responsable du projet arbitre avant `execution`.

## 6. Construire, puis contrôler chaque lot

Après `execution`, relancer `validation` en mode résultat. Son verdict doit correspondre aux essais réellement réalisés ; les preuves manquantes restent « non vérifié ».

Demander `execution` sur le plan approuvé. Pour une landing page : structure, contenus, style, formulaire seulement si nécessaire, puis prévisualisation. Après chaque lot, vérifier l'affichage sur mobile et ordinateur, les liens, les erreurs et l'objectif de la page. Consigner dans `QUALITE.md` ce qui a été testé et ce qui reste « non vérifié ». Une clé ou un mot de passe va dans le `.env` local ou dans un coffre de secrets adapté, jamais dans Git ; `.env.example` ne contient que des noms et exemples sans secrets.

## 7. Clore selon le type de projet

- **Projet personnel** : revoir `QUALITE.md`, noter les limites, faire `close` et reprendre plus tard avec `prime`.
- **Mission client** : si convenu, préparer la recette, le guide, les accès, les sauvegardes, les coûts récurrents et la livraison. Le devis et la facture suivent l'accord commercial et les obligations applicables ; le framework ne les déclenche pas systématiquement. Obtenir la validation humaine avant publication en production ou envoi au client.

## Exemple de conversation de départ

> « Je crée une landing page pour un artisan. Lis les règles du dossier et aide-moi à remplir `projet/PROFIL.md`. Propose le parcours minimal, les étapes utiles et les outils à activer uniquement au moment nécessaire. Explique chaque mot technique. Avant de construire ou de connecter un service, montre-moi le plan et ce qui demande ma décision. »

À la fin de chaque séance : `close` résume le réalisé, les preuves et la prochaine action. À la reprise : `prime` relit cet état. Si le besoin évolue, mettre à jour le profil et le plan au lieu de forcer le parcours initial.
