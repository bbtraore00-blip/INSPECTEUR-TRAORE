# Commencer ici

Ce guide t’accompagne depuis la copie du framework jusqu’à la première étape de ton projet. Tu n’as pas besoin de savoir programmer.

## 1. Crée ta copie

Le moyen le plus simple est d’avoir un compte GitHub. [Crée un compte gratuit](https://github.com/signup) si tu n’en as pas, puis ouvre **[Créer ma copie du framework](https://github.com/Housseinhaj/framework-projets-ia/generate)**. Choisis un nom pour ta copie et clique sur **Create repository**. Tu peux la garder privée. Le framework original ne sera pas modifié.

Sans compte GitHub, tu peux [télécharger les fichiers en ZIP](https://github.com/Housseinhaj/framework-projets-ia/archive/refs/heads/main.zip), les décompresser et ouvrir le dossier dans un outil IA. Tu n’auras alors pas de dépôt GitHub personnel.

Un **dépôt** est simplement un dossier de projet conservé sur GitHub. Le framework est gratuit. Certains assistants ou services peuvent demander un compte, un abonnement ou une API payante : vérifie avant d’activer quoi que ce soit. Tu peux lire et copier les fichiers sans payer le framework.

## 2. Ouvre les fichiers dans ton assistant IA

La copie est maintenant sur GitHub, mais elle n’est pas automatiquement ouverte dans ton assistant. Choisis une méthode :

- **Assistant connecté à GitHub** : connecte ton compte GitHub dans l’assistant, puis sélectionne le dépôt que tu viens de créer.
- **Assistant installé sur ton ordinateur** : dans ton nouveau dépôt, clique sur **Code**, puis **Download ZIP**. Décompresse le fichier et demande à l’assistant d’ouvrir ce dossier comme projet.

Il faut que l’assistant puisse lire les fichiers du dossier. Si tu ne vois pas comment ouvrir un dépôt ou un dossier dans ton outil, demande-lui ou consulte son aide avant de continuer. Ne colle jamais de mot de passe ni de clé secrète dans une conversation.

## 3. Lance `start` dans le champ de message de l’assistant

N’écris pas `/start` dans GitHub. Écris-le dans la conversation de l’assistant, une fois le dépôt ou le dossier ouvert. Le raccourci dépend de l’outil :

| Outil | Pour lancer le guide |
|---|---|
| **Codex** | Dans l’application, choisis le Skill `start` dans la liste des Skills. Dans Codex CLI ou l’extension, écris `$start` ou ouvre `/skills` et choisis `start`. |
| **Claude Code** | Écris `/start` dans la conversation du projet. |
| **OpenCode** | Écris `/start` pour la commande du projet, ou `@start` pour demander le Skill. |
| **OpenChamber** | Écris `$` puis choisis le Skill `start` dans la liste. Le menu `/` sert aux commandes. |

Si le raccourci n’apparaît pas ou n’est pas reconnu, copie ce message dans la conversation de l’assistant, avec le dossier du framework ouvert :

> Lis `AGENTS.md` et `.agents/skills/start/SKILL.md`. Confirme que tu vois ces fichiers, puis guide-moi une étape à la fois. Je débute. Explique les mots techniques simplement et propose-moi un plan avant toute modification.

Si l’assistant ne peut pas lire le dossier, il doit te le dire. Il ne faut pas lui demander de prétendre qu’il l’a lu.

## 4. Réponds à la première question

Le guide te demande si tu pars d’une idée neuve, d’un projet existant, d’une application à étudier avec les droits nécessaires, ou si tu ne sais pas encore. Réponds simplement. Il choisira avec toi la prochaine étape et expliquera les termes utiles au moment où ils deviennent nécessaires.

L’assistant doit proposer un plan avant de modifier le projet. Tu gardes la décision pour les coûts, les données, la sécurité et les actions qui demandent ton autorisation. Les services payants ne sont jamais activés sans ton accord.

**Tu reprends un projet existant ?** Ouvre le dossier de ce projet dans l’assistant, puis lance `start`. Le Skill `init` sert à examiner le projet et préparer ses consignes lorsque `CLAUDE.md` ou `AGENTS.md` manque ; il ne doit pas écraser les fichiers existants.

**Tu veux comprendre la suite ?** Le [parcours universel](PARCOURS-UNIVERSEL.md) décrit les étapes d’un projet. L’assistant te dirige vers les autres guides seulement quand ils sont utiles.
