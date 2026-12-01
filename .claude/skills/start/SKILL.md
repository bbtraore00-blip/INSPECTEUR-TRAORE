---
name: start
description: Accueillir un utilisateur dans le framework, détecter projet neuf, existant ou repris, puis proposer le prochain parcours sans installer ni construire automatiquement.
---

# Démarrage guidé

Appliquer `MODE-GUIDE.md` : situer l’étape, expliquer les mots nouveaux, guider une petite action à la fois et montrer la preuve avant de continuer.

Lire `MODES.md` et `PARCOURS-UNIVERSEL.md`. Commencer par expliquer en deux phrases ce qu'est le framework : un dossier de méthode, de fiches et de Skills, pas une application qui fabrique automatiquement un site. Inspecter le dossier actuellement ouvert avant d'écrire. Lire `AGENTS.md`, `projet/STATUT.md`, `projet/PROFIL.md` et `projet/PLAN.md` s'ils existent, puis regarder les fichiers et l'historique du projet. Ne jamais supposer que l'on se trouve dans une copie neuve du framework. Si les fichiers ne permettent pas déjà de connaître la situation, poser cette première question : « Pars-tu de zéro, d'un projet dont tu as le code, d'une application à étudier avec les droits nécessaires, ou tu ne sais pas encore ? » Ne pas la reposer si la réponse est déjà dans les fichiers ou dans l'échange.

Ne demande pas à l'utilisateur de sélectionner un appareil ou un système d'exploitation. Consulte `COMPATIBILITE-ENVIRONNEMENTS.md`, repère les capacités que l'assistant a réellement dans la session et adapte les actions à ces capacités. Le même accueil et le même parcours fonctionnent sur ordinateur, téléphone ou tablette ; si l'outil courant ne peut pas exécuter du code, avance sur les tâches possibles et consigne les tests qui restent à faire dans un environnement accessible.

Si la personne répond « je ne sais pas », demander au plus trois éléments courts : a-t-elle une idée, un dossier/code, une URL/capture ou rien ; qui utilisera le résultat ; existe-t-il des données privées ? Proposer alors un point de départ sans inventer.

Classer la situation selon les faits observés :

- **Copie neuve du framework** : règles présentes, profil encore vierge. Faire une visite courte si l'utilisateur le souhaite, puis aider à remplir le profil.
- **Projet déjà commencé** : code ou décisions existants. Préserver l'existant et lire `parcours/REPRISE-EXISTANT.md` si disponible. Si `CLAUDE.md` manque dans Claude Code, guider vers la commande native `/init`, puis relire et enrichir le fichier avec le but du produit et les usages. Dans les autres assistants, appliquer le Skill portable `init` pour `AGENTS.md` et l'adaptateur Claude si utile.
- **URL, captures ou documents seulement** : vérifier les droits d’accès et de réutilisation, inventorier les écrans, parcours et documents visibles. Le code serveur, la base, les secrets et les règles internes ne se déduisent pas de l’interface. Proposer une reconstruction originale par petits lots.
- **Projet en cours ou déjà livré** : profil et plan renseignés. Résumer l'état réel avec `prime`, puis proposer la prochaine action ou `evoluer` si une nouvelle fonctionnalité est demandée.
- **Situation incertaine** : montrer les indices observés et demander seulement les informations indispensables avant de modifier des fichiers.

Pour une nouvelle mission, obtenir progressivement : résultat voulu et public, type de projet envisagé, données et sensibilité, client ou usage personnel, contraintes de budget et délai. Commencer `projet/PROFIL.md`, puis formuler un premier `projet/BRIEF.md` proportionné au besoin. Marquer « à confirmer » plutôt qu'inventer. Proposer uniquement les parcours utiles (landing page, webapp, dashboard, n8n, reprise, livraison client) et expliquer les termes nouveaux. Les fiches de devis, facture ou livraison ne deviennent actives que si la mission le demande.

Proposer au début le mode **express** ou **accompagné** selon `MODES.md`, en donnant la raison en une phrase, puis demander sa confirmation avant de le consigner dans `projet/PROFIL.md`. Si la personne dit « je ne sais pas », faire la première étape en mode accompagné et lui laisser confirmer ou changer le mode ensuite. Ne pas bloquer l'accueil sur ce choix, mais ne pas présenter le mode comme confirmé sans sa réponse. Montrer dans tous les cas l'étape actuelle, le résultat attendu et la prochaine action ; adapter le détail des explications aux réponses et aux difficultés constatées.

Pour toutes les catégories de projet, suivre `PARCOURS-UNIVERSEL.md` : une question nécessaire à la fois, un prochain pas, une preuve. Afficher à chaque passage : question utile → action que l’assistant réalise → décision humaine seulement si nécessaire → preuve légère (lien, test ou ligne de statut). Ne pas demander un document inutile en mode express. Après le profil, annoncer explicitement le parcours `parcours/SOCLE-TECHNIQUE.md` : front-end, back-end, base de données, hébergement, domaine/DNS. Proposer de le parcourir une étape à la fois avant de figer le plan ; marquer chaque couche « utile », « non nécessaire » ou « à confirmer ».

Avant tout MCP, plugin, outil ou sous-agent, lire `integrations/ACTIVATION-PROGRESSIVE.md` s'il existe ; montrer besoin, données, permissions et coût. Installer ou connecter seulement après choix du besoin, des permissions et du coût par la personne responsable ; effectuer ensuite les gestes techniques autorisés et vérifier le résultat. Ne pas lui déléguer les gestes que l’assistant peut accomplir ; lui laisser la saisie des secrets et les autorisations humaines. Terminer par un **handoff** court et consigné dans `projet/STATUT.md` si ce fichier existe : type de situation détecté, profil connu et inconnu, parcours recommandé, première preuve à produire et une seule prochaine action. Si l'idée est floue, suggérer `brainstorm` ; si elle est précise, `architect` puis `plan-projet` ; si le projet existe, `prime` ou `init` selon le manque constaté. Ne pas construire pendant le simple accueil.
