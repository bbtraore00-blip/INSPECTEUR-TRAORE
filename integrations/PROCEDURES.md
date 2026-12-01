# Activer un outil seulement quand le lot le demande

**But :** rendre l'ajout d'un Skill, agent, plugin, MCP ou service compréhensible et réversible. **Mots utiles :** un Skill est une procédure donnée à l'assistant ; un MCP relie l'assistant à un outil externe ; un plugin regroupe des capacités ; un sous-agent exécute une sous-tâche délimitée. Commencer par [l'activation progressive](ACTIVATION-PROGRESSIVE.md) et noter le choix dans [CATALOGUE.md](CATALOGUE.md).

## 1. À l'ouverture : instructions et Skills locaux

Lire `COMMENCER-ICI.md`, ouvrir une copie du projet et demander `/start` ou un démarrage guidé. Vérifier que l'assistant charge `AGENTS.md` ou `CLAUDE.md`, puis essayer `prime` sur un état fictif. Dans Claude Code, vérifier les Skills détectés avec les commandes natives disponibles dans la version installée ; dans Codex et OpenCode, utiliser le sélecteur de Skills ou une demande en langage naturel. Aucun compte externe n'est requis. Ne pas multiplier les alias slash si un nom natif entre en conflit : appeler le Skill par son nom complet ou en langage naturel.

## 2. Au cadrage : design et plan

Employer `brainstorm` si le besoin est flou, `architect` pour les choix nécessaires, puis `plan-projet` pour un lot. `challenge` est facultatif pour une décision risquée. Avant un outil de design ou un agent spécialisé, consigner : résultat attendu, source et version, permissions, données visibles, coût, test fictif et moyen de retrait. Préférer une fonction native déjà disponible si elle répond au besoin. Une maquette ou un agent ne vaut pas approbation du plan.

## 3. Pendant la construction : navigateur, tests, base et MCP

Pour une interface, activer une prévisualisation et contrôler visuellement mobile, bureau et clavier. Pour une base, établir d'abord le modèle de données, les rôles, les règles d'accès, les sauvegardes et le test de restauration. Vérifier la documentation officielle du fournisseur choisi au moment du projet. Un MCP n'est utile que si une action externe concrète est nécessaire ; donner le minimum de droits et commencer sur des données fictives. Les secrets restent dans un gestionnaire ou des variables locales non versionnées, jamais dans `AGENTS.md`, un Skill, `.env.example` ou le dépôt.

## 4. Travail parallèle : sous-agents et plugins

Déléguer uniquement des sous-tâches indépendantes dont la sortie est vérifiable. Pour chaque sous-agent : objectif, fichiers autorisés, permissions, critère d'arrêt, preuve et responsable de l'intégration. Revoir ses changements avant de les accepter. Pour un plugin, lire ses dépendances et permissions, vérifier sa provenance, tester une capacité fictive et documenter comment le désactiver. Un catalogue complet n'implique aucune installation automatique.

## 5. Automatisation n8n

Commencer avec [l'exemple original](exemples-n8n/README.md) hors production. Vérifier la version locale, l'import, les sorties valide/invalide/doublon et l'absence d'identifiants. Avant une vraie connexion : définir propriétaire des comptes, destination, conservation des données, erreurs et répétitions sur plusieurs exécutions. Une notification à un tiers exige une relecture et une approbation explicites.

## 6. Publication, livraison et exploitation

Choisir hébergement et DNS après preuve locale et vérification des coûts. Tester URL, accès, sauvegarde et retour arrière en prévisualisation. La production et le transfert au client attendent l'accord humain explicite après contrôles. Activer monitoring, dashboard, maintenance, devis ou facture uniquement si le projet et son contrat le demandent.

## Fiche de décision à recopier

| Question | Réponse du projet |
|---|---|
| Capacité et besoin précis | |
| Fonction native déjà disponible | |
| Source officielle, version, licence | |
| Données et permissions minimales | |
| Coût et propriétaire du compte | |
| Test fictif et résultat observé | |
| Désactivation ou retour arrière | |
| Décision de la personne responsable du projet et date | |

**Références à vérifier à la date du projet :** [Claude Code Skills](https://code.claude.com/docs/en/skills), [MCP](https://code.claude.com/docs/en/mcp), [sous-agents](https://code.claude.com/docs/en/sub-agents), [plugins et sécurité](https://code.claude.com/docs/en/plugins/security), [OpenCode Skills](https://opencode.ai/docs/skills), [n8n workflows](https://docs.n8n.io/workflows/).
