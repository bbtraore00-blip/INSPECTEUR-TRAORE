# Sources publiques et actualisation

Le framework emploie des synthèses originales et n’inclut aucun support de formation privé. Vérifier les versions et licences avant de reprendre un outil.

- [Kit public de Brice / Noésia](https://github.com/BriGadja/noesia-claude-code-kit) : inspiration pour le cycle de projet et l’accueil guidé.
- [Documentation officielle Claude Code](https://code.claude.com/docs/) et [dépôt Claude Code](https://github.com/anthropics/claude-code).
- [GitHub Spec Kit](https://github.github.com/spec-kit/), [OpenSpec](https://github.com/Fission-AI/OpenSpec), [Superpowers](https://github.com/obra/superpowers), [BMad](https://docs.bmad-method.org/start/build-your-first-change/) : méthodes comparées.
- [MDN Web Docs](https://developer.mozilla.org/en-US/docs/Learn_web_development), [Playwright](https://playwright.dev/docs/intro), [Lighthouse](https://developer.chrome.com/docs/lighthouse/overview) : développement et vérification.

Consigner dans le projet la source exacte, sa date de consultation, ce qui a été vérifié et ce qui reste une hypothèse.

## Démarrer avec GitHub et les assistants IA — consulté le 30 novembre 2026

- [Créer un dépôt depuis un modèle GitHub](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template) — copie personnelle créée à partir d’un dépôt modèle.
- [Compétence (Skill) dans Codex](https://developers.openai.com/codex/skills) — emplacement des Skills du projet et méthodes pour les invoquer dans Codex.
- [Premiers pas avec Claude Code](https://code.claude.com/docs/en/overview) — surfaces disponibles et ouverture de Claude Code dans un projet.
- [Skills dans OpenCode](https://opencode.ai/docs/skills/) et [commandes dans OpenCode](https://opencode.ai/docs/commands/) — détection et invocation des Skills et commandes du projet.
- [Skills dans OpenChamber](https://github.com/openchamber/openchamber/blob/main/packages/docs/content/docs/skills.mdx) — sélection des Skills depuis l’interface.
- [Installer et utiliser OpenChamber](https://github.com/openchamber/openchamber/blob/main/packages/docs/content/docs/install.mdx) — environnements et prérequis selon le mode d’installation.

Les raccourcis peuvent varier selon l’application et sa version. Les instructions de `COMMENCER-ICI.md` proposent un message en langage courant comme solution de secours.

# Références techniques — vérification des secrets

Sources primaires consultées le 29 novembre 2026 :

- [README officiel de Gitleaks Action](https://github.com/gitleaks/gitleaks-action/blob/e0c47f4f8be36e29cdc102c57e68cb5cbf0e8d1e/README.md) — l'action a été évaluée ; son dépôt indique qu'un compte d'organisation doit demander une clé de licence actuellement gratuite. Son mode push/PR analyse les changements transmis à l'événement.
- [Version officielle du scanner Gitleaks 8.30.1](https://github.com/gitleaks/gitleaks/releases/tag/v8.30.1) — version fixée par le script ; dernière publication vérifiée le 29 novembre 2026.
- [Licence MIT de Gitleaks 8.30.1](https://github.com/gitleaks/gitleaks/blob/v8.30.1/LICENSE) et [documentation du CLI](https://github.com/gitleaks/gitleaks/blob/v8.30.1/README.md) — scanner libre, détection dans les dépôts et options de masquage.
- [Empreintes des archives de la version 8.30.1](https://github.com/gitleaks/gitleaks/releases/download/v8.30.1/gitleaks_8.30.1_checksums.txt) — empreintes officielles des plateformes prises en charge, comparées avant exécution.
- [Runners GitHub hébergés](https://docs.github.com/en/actions/reference/runners/github-hosted-runners) — étiquettes standard Linux, Windows et macOS et gratuité des runners standards sur dépôt public.
- [Facturation officielle GitHub Actions](https://docs.github.com/en/actions/concepts/billing-and-usage) — runners standards gratuits sur dépôts publics ; les runners plus puissants et certains usages privés peuvent être facturés selon les conditions du compte.

Le choix retenu est le CLI MIT plutôt que l'action : cela évite la demande d'une clé distincte pour les comptes d'organisation et permet d'exécuter une analyse complète de l'historique accessible depuis la révision clonée. Aucun service de scan tiers ne reçoit le code.

Les contrôles sont lancés sur les runners standards `ubuntu-24.04`, `windows-2022` et `macos-15`. La documentation de facturation consultée indique que les runners standards sont gratuits sur les dépôts publics ; les runners plus puissants ne le sont pas nécessairement. Ne pas les remplacer sans revérifier les coûts.

Les coûts et limites des autres services d'un projet doivent être vérifiés dans `projet/COUTS.md` à partir des pages tarifaires officielles au moment de leur activation.
