# Première utilisation, pas à pas

## 1. Préparer un projet fictif

Copier le framework vers un nouveau dossier vide avec `python3 scripts/nouveau_projet.py /chemin/vers/mon-projet` ou copier le dossier manuellement. Le script refuse d'écraser un dossier existant et crée une mémoire personnelle neuve. Il ne lance aucune installation.

## 2. Ouvrir l'assistant choisi

Ouvrir le nouveau dossier dans Claude Code, Codex, OpenCode ou OpenChamber. Lancer `start` (`/start` dans Claude Code ou OpenCode, `$start` dans Codex si le Skill est détecté) ou demander : « Applique le Skill start. Lis les règles, explique-moi le dossier en français simple, puis aide-moi à remplir le profil pour une landing page fictive. » Vérifier dans l'outil que les règles et Skills ont bien été chargés ; voir `COMPATIBILITE.md`.

## 3. Décider avant de construire

Décrire le client fictif, l'action attendue et les données. Demander `brainstorm`, puis `architect` si plusieurs composants sont nécessaires. Préparer `projet/PLAN.md` et appliquer `validation`. Écrire la décision de la personne responsable du projet avant `execution`.

## 4. Avancer par petites preuves

Construire un premier lot, le tester et noter le résultat. Utiliser `QUALITE.md` pour distinguer « testé » et « supposé ». Faire `close` en fin de séance ; faire `prime` à la reprise.

## 5. Passer à un projet réel

Créer un **nouveau dossier**. Reprendre la même méthode, avec les parcours et connexions adaptés. Ne transférer aucune donnée client dans le projet fictif ni dans un service externe sans décision sur la confidentialité.

**Si le projet existe déjà** (par exemple un site récupéré depuis Lovable), lire `parcours/REPRISE-EXISTANT.md` avant de copier quoi que ce soit. Dans Claude Code, si `CLAUDE.md` manque, lancer la commande native `/init` à la racine ; relire son analyse technique et compléter le but du produit et les usages. Dans Codex ou OpenCode, utiliser le Skill portable `init` pour préparer `AGENTS.md` et, si Claude Code sera utilisé, `CLAUDE.md`. Ne pas remplacer les règles déjà présentes.

Pour voir le cycle complet, la reprise d'un projet existant avec `/init`, les étapes facultatives et le cas client, lire `GUIDE-UTILISATEUR.md`. Pour les Skills, agents, commandes, MCP, plugins et outils à activer selon le stade, lire `integrations/ACTIVATION-PROGRESSIVE.md`.
