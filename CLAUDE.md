@AGENTS.md

# Adaptation Claude Code

Les règles communes sont dans `AGENTS.md`. Vérifie avec `/context` qu'elles ont été chargées. Utilise les Skills du dossier `.claude/skills/` si cette version de Claude Code les détecte. `/plan` et `/clear` sont natifs : `/plan` prépare le travail, `/clear` ouvre un nouveau contexte après la clôture et la sauvegarde des décisions. Les instructions Markdown n'imposent pas une barrière technique ; configure des permissions ou hooks adaptés aux risques avant tout projet sensible.

`/init` est également natif dans Claude Code. Ce dossier contient déjà `CLAUDE.md` et `AGENTS.md` : utiliser `/init` seulement pour examiner des améliorations propres au projet, puis relire les changements proposés et préserver l'import `@AGENTS.md`. La procédure portable `init` se trouve dans `.agents/skills/` pour les autres assistants ; elle n'est pas dupliquée ici afin d'éviter un conflit de nom avec la commande native.
