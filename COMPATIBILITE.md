# Compatibilité des assistants

**État des preuves :** la structure des fichiers et la copie dans un nouveau projet sont vérifiées localement par les scripts du dépôt. La découverte effective des Skills, les permissions et l'exécution des commandes dans chaque version de Claude Code, Codex, OpenCode et OpenChamber restent à vérifier sur un projet fictif avec les outils installés. Le tableau ci-dessous décrit l'adaptation prévue, pas une certification multi-assistant.

Le workflow de `METHODE.md` est le contrat portable. Les commandes et chemins sont des adaptateurs. Ne pas confondre compatibilité des fichiers avec équivalence des permissions ou des résultats.

Le système d'exploitation n'est pas un choix à faire au démarrage. Pour l'accès depuis ordinateur, téléphone ou tablette, l'adaptation aux capacités de session, les voies de repli et la compatibilité responsive des applications web, suivre `COMPATIBILITE-ENVIRONNEMENTS.md`.

`start` est un Skill propre à ce framework : `.claude/skills/start/` pour Claude Code, `.agents/skills/start/` pour Codex et OpenCode, plus le raccourci `.opencode/commands/start.md`. Selon l'outil, invoquer `/start`, `$start`, le sélecteur de Skills ou une demande en langage naturel. Vérifier sa découverte dans la version installée avant de compter sur le raccourci.

| Outil | Instructions | Skills | Contrôle à effectuer |
|---|---|---|---|
| Claude Code | `CLAUDE.md` importe `AGENTS.md` | `.claude/skills/` | Vérifier `/context`, `/skills`, `/plan`, `/clear`, permissions et hooks |
| Codex | `AGENTS.md` | `.agents/skills/` | Vérifier la découverte des Skills et les permissions disponibles |
| OpenCode | `AGENTS.md` | `.agents/skills/` et raccourcis `.opencode/commands/` | Vérifier noms, agents, plugins et règles de permission dans la version installée |
| OpenChamber | S'appuie sur son environnement OpenCode ; confirmer la configuration réelle | Skills gérés aussi dans l'interface | Vérifier que le projet, le Skill et le MCP sont effectivement visibles |

`.agents/skills/` est la source de référence. `.claude/skills/` contient des **copies ordinaires**, synchronisées par `python3 scripts/synchroniser_skills.py --write` et contrôlées en CI par la même commande sans option. `init` reste uniquement dans `.agents/skills/` : Claude Code possède déjà `/init`, comme l'explique `CLAUDE.md`. Les commandes `.opencode/commands/` sont des raccourcis qui renvoient au Skill portable ; elles n'en recopient pas le contenu. OpenCode peut montrer les deux chemins : vérifier les éventuels doublons avant usage.

`/init`, `/plan` et `/clear` sont natifs dans Claude Code. Sur un projet existant sans `CLAUDE.md`, `/init` crée un premier fichier à partir du code ; si le fichier existe, la commande suggère des améliorations. Relire et compléter le but du produit, les usages et les consignes récurrentes, puis vérifier le chargement avec `/context all`. Dans une copie neuve du framework, `CLAUDE.md` et `AGENTS.md` existent déjà : `/init` est facultatif. OpenCode reçoit ici des raccourcis `/init` et `/plan` ; `/init` applique le Skill portable `.agents/skills/init/` sans écraser les instructions existantes. Le Skill `validation` prépare une revue du plan ; `execution` travaille uniquement sur un plan approuvé. `/clear` dépend du mécanisme natif de nouvelle conversation de chaque outil : aucun simple prompt ne peut garantir l'effacement du contexte. Dans un outil sans alias `/...`, formuler la demande en langage naturel. Un changement d'assistant commence toujours par `prime` et la lecture des décisions, jamais par une supposition sur l'état de la conversation précédente.

**Test de compatibilité** : sur un projet fictif, vérifier chargement des règles, découverte d'un Skill, refus d'une action non approuvée, reprise de contexte et résultat d'un test. Noter outil, version, date et résultat dans `projet/DECISIONS.md`.

La CI du framework a réussi ses contrôles sur Linux, Windows et macOS ; les exécutions sont consignées dans `TEST-ACCEPTATION.md`. Cette preuve couvre les contrôles du dépôt dans ces trois environnements ; elle ne certifie pas chaque version d'assistant, téléphone, tablette ou configuration personnelle.

## Autres modèles et fournisseurs

La méthode par fichiers (`AGENTS.md`, profil, plan, décisions, statut, recette) ne dépend pas d’un fournisseur. Sur OpenAI, Anthropic, Gemini, DeepSeek, Grok, Qwen, Mistral ou un autre modèle, commencer par vérifier la lecture des fichiers et les outils réellement disponibles. Les commandes `/...`, Skills, MCP et sous-agents peuvent être absents ou différents : appliquer alors les instructions en langage naturel. Ne pas annoncer une compatibilité complète sans essai dans la version concernée.
