# Framework Projets IA

Un guide en français pour créer ou reprendre un site, une application privée ou professionnelle, un tableau de bord ou une automatisation avec un assistant IA. Il fournit une méthode et des Skills ; il ne crée pas une application à lui seul.

Créé par **Moussa EL HAGE** — concepteur de solutions numériques avec l’IA.

## Commencer

Tu n’as pas besoin de savoir programmer. **Un ordinateur est recommandé** pour ouvrir les fichiers et créer une application.

### 1. Crée ta copie GitHub

[**Créer ma copie du framework**](https://github.com/Housseinhaj/framework-projets-ia/generate)

Connecte-toi à GitHub, choisis un nom, puis clique **Create repository**. Tu peux garder ta copie privée. [Crée un compte GitHub gratuit](https://github.com/signup) si tu n’en as pas. Sans compte, tu peux [télécharger le framework en ZIP](https://github.com/Housseinhaj/framework-projets-ia/archive/refs/heads/main.zip), mais tu n’auras pas de dépôt personnel.

### 2. Ouvre ta copie dans un assistant IA

Créer la copie ne l’ouvre pas automatiquement dans ton assistant. Soit tu connectes GitHub dans un assistant qui le permet et tu sélectionnes ton nouveau dépôt, soit tu cliques **Code → Download ZIP**, tu décompresses le fichier, puis tu ouvres ce dossier dans l’assistant. Le guide [COMMENCER-ICI.md](COMMENCER-ICI.md) montre comment faire selon l’outil.

### 3. Lance le guide dans la conversation

Une fois le projet ouvert dans l’assistant, lance le Skill `start` depuis sa liste de Skills ou utilise le raccourci indiqué dans [COMMENCER-ICI.md](COMMENCER-ICI.md). Si aucun raccourci ne marche, colle ce message dans la conversation :

> Lis `AGENTS.md` et `.agents/skills/start/SKILL.md`. Confirme que tu vois ces fichiers, puis guide-moi une étape à la fois. Je débute. Explique les mots techniques simplement et propose-moi un plan avant toute modification.

L’assistant doit pouvoir lire le dossier du framework. Si tu ne sais pas comment l’ouvrir, suis le guide [Commencer ici](COMMENCER-ICI.md). Le framework est gratuit ; certains assistants et services peuvent être payants. Vérifie les coûts avant d’activer un service.

La copie de départ contient déjà les consignes et le Skill `start` : tu n’as pas à installer un Skill séparément. Selon l’assistant, le raccourci peut varier ou ne pas être disponible ; le message ci-dessus est la solution de secours. Pour une copie locale avancée, le script `scripts/nouveau_projet.py` reste disponible et nécessite un terminal.

## Faire un retour

Après un essai, [consulte le guide d'essai](ESSAI-DEBUTANT.md), puis [ouvre un retour d'expérience](https://github.com/Housseinhaj/framework-projets-ia/issues/new?template=retour-experience.yml). Les retours aident à repérer ce qui est clair et ce qui doit être amélioré. N'inclus aucun mot de passe, clé, donnée privée ou renseignement personnel.

## Comment il t'accompagne

Le chemin commun est : **comprendre le besoin → choisir les composants utiles → planifier un petit lot → réaliser → vérifier → clore ou livrer selon le projet**. À chaque étape, l'assistant indique la prochaine action, explique les mots nécessaires et montre une preuve légère. Il peut proposer Skills, agents, MCP ou plugins au moment utile. La personne arbitre les choix de coût, données, sécurité ou comportement ; elle garde la saisie des secrets et les autorisations humaines.

Pour chaque projet neuf, le profil demande le niveau d'accompagnement et rend le budget explicite, y compris « inconnu ». Le registre `projet/COUTS.md` sert à vérifier tarifs, quotas, dépassements et données transmises. Tant que le prix n'est pas vérifié et le choix humain confirmé, l'assistant peut concevoir une option mais ne doit pas activer un service payant.

Le [mode express ou accompagné](MODES.md) adapte la longueur des explications et documents, tout en gardant les contrôles essentiels. [COMMENCER-ICI.md](COMMENCER-ICI.md) détaille la première séance ; [PARCOURS-UNIVERSEL.md](PARCOURS-UNIVERSEL.md) décrit la suite et [TESTER-UN-PROJET.md](TESTER-UN-PROJET.md) explique les vérifications.

| Besoin | À ouvrir au moment utile |
|---|---|
| Interface, design, responsive, boutons et couleurs | `parcours/LANDING-PAGE.md`, Skill `design`, `QUALITE.md` |
| Front-end, back-end, base, hébergement, domaine et DNS | `parcours/SOCLE-TECHNIQUE.md` |
| Sécurité, données et régression | `SECURITE.md`, `TESTER-UN-PROJET.md` |
| Automatisation, MCP, plugins et sous-agents | `integrations/ACTIVATION-PROGRESSIVE.md`, `agents/ROLES.md` |
| Projet existant ou POC/MVP | `parcours/REPRISE-EXISTANT.md`, Skill `init` |

## État des preuves

La structure, les copies de Skills, la création d'un projet et l'analyse Gitleaks de l'historique sont contrôlées automatiquement. Le [test d'acceptation](TEST-ACCEPTATION.md) décrit les preuves locales et les runs CI. Les six contrôles Playwright déjà réussis sur l'exemple fictif utilisaient Chromium, Firefox et WebKit en formats ordinateur et mobile ; leur [run GitHub Actions](https://github.com/Housseinhaj/framework-projets-ia/actions/runs/46175826165) est consultable. Un premier blocage de navigateur s'est produit dans un environnement de test local Mac ; les scénarios ont ensuite réussi sur un runner Linux. Cela ne constitue pas un essai physique de tous les appareils. La découverte des Skills et l'expérience réelle d'un débutant dépendent encore de l'assistant utilisé : [l'essai personnel du démarrage](ESSAI-DEBUTANT.md) reste nécessaire avant de déclarer le parcours pleinement validé.

Le parcours ne dépend d'aucun appareil précis. La vérification a réussi sur Linux, Windows et macOS dans [GitHub Actions](https://github.com/Housseinhaj/framework-projets-ia/actions/runs/46277097986). L'usage depuis un téléphone ou une tablette dépend des accès que l'assistant fournit dans son application ; les appareils physiques ne sont pas tous certifiés. Le [guide de compatibilité des environnements](COMPATIBILITE-ENVIRONNEMENTS.md) explique comment avancer sans choisir un système et sans présenter comme exécuté un test qui ne l'a pas été.

## Sources et licence

Les références publiques sont dans [SOURCES.md](SOURCES.md). Le [kit public de Brice](https://github.com/BriGadja/noesia-claude-code-kit) a inspiré certaines idées de parcours ; aucun support privé de formation n'est redistribué. Licence [MIT](LICENSE).
