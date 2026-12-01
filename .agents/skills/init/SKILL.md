---
name: init
description: Initialiser les instructions d'un nouveau projet ou reprendre un dépôt existant sans AGENTS.md ou CLAUDE.md, puis les améliorer sans écraser l'existant.
---

# Initialisation du projet

Appliquer `MODE-GUIDE.md` : situer l’étape, expliquer les mots nouveaux, guider une petite action à la fois et montrer la preuve avant de continuer.

Inspecter en lecture seule le dossier ouvert, son historique et ses instructions existantes (`AGENTS.md`, `CLAUDE.md`, `.claude/`). Vérifier la cible et distinguer **copie neuve du framework** et **projet existant importé**. Ne pas supposer que les fichiers ou les technologies du framework sont déjà présents dans un dépôt tiers.

Dans **Claude Code**, `/init` est natif. Pour un projet existant sans `CLAUDE.md`, indiquer à l'utilisateur d'exécuter `/init` à la racine après l'inventaire ; cette commande analyse le code et génère un premier fichier. Relire le résultat : compléter le but du produit, le public, les usages, les commandes de test réellement vérifiées, les contraintes, les pratiques récurrentes et les points non connus. Si `CLAUDE.md` existe, `/init` propose des améliorations selon la version actuelle ; comparer avant toute modification. Préserver `AGENTS.md` existant et, si les deux fichiers servent, éviter les règles contradictoires. Vérifier le chargement avec `/context all`.

Dans **Codex, OpenCode ou un autre assistant**, adapter le même résultat : créer `AGENTS.md` seulement s'il manque, à partir de faits vérifiés ; créer un `CLAUDE.md` court avec `@AGENTS.md` uniquement si Claude Code sera utilisé. Pour une copie neuve du framework, les deux fichiers existent déjà : proposer uniquement les compléments propres au projet. Ne pas remplacer une application existante ou ses instructions par le modèle vierge.

Ne pas installer de MCP, plugin, outil ou sous-agent pendant cette initialisation. Signaler les capacités qui pourraient être utiles plus tard selon `integrations/ACTIVATION-PROGRESSIVE.md` si ce fichier est présent. Terminer par un état clair : type de projet détecté, instructions présentes, changements effectués, chargement vérifié ou non, inconnues et prochaine action.
