# Activer les capacités au moment utile

Pour les gestes concrets et la fiche de décision, lire [PROCEDURES.md](PROCEDURES.md). Les exemples n8n sont dans [exemples-n8n](exemples-n8n/README.md).

Le framework fournit des **instructions et Skills**. L’assistant réalise les installations et connexions utiles au stade du projet après avoir vérifié la source, les permissions et le coût ; la personne garde la saisie des mots de passe et les autorisations humaines. Aucune installation universelle n’est requise. Les niveaux ci-dessous servent de repères ; ils ne forcent aucune technologie et ne sont pas liés à un numéro de chapitre. Vérifier d'abord la capacité déjà native dans l'assistant, puis envisager un ajout.

| Stade du projet | Capacité disponible ou à envisager | Déclencheur réel |
|---|---|---|
| Découverte | `AGENTS.md`, `CLAUDE.md`, Skills du dossier, commandes natives de l'assistant | Dès l'ouverture du projet ; vérifier leur chargement, sans installer de service |
| Cadrage et plan | Skills `brainstorm`, `architect`, `validation` ; agent de planification natif si présent | Besoin à qualifier ou solution à concevoir |
| Création de page | Prévisualisation navigateur et contrôle visuel ; outil de design si utile | Interface à vérifier sur plusieurs écrans |
| Application ou données | MCP, base, stockage, authentification, tests adaptés | Données ou actions externes indispensables au besoin validé |
| Travail volumineux | Sous-agents avec tâche, périmètre, permissions et sortie distincts | Sous-tâches indépendantes dont la délégation apporte un gain vérifiable |
| Automatisation | n8n et modèles adaptés | Déclencheur, destinataire, erreurs et doublons définis |
| Mission client | Outils de devis, facturation, livraison et suivi | Contrat, obligations et transfert réellement prévus |
| Exploitation | Monitoring, analytics, sauvegardes, maintenance | Service publié avec responsable et indicateurs définis |

**Avant chaque installation ou connexion**, faire une fiche dans `CATALOGUE.md` : besoin, alternative déjà disponible, source officielle, version, licence, coût, données transmises, permissions minimales, compte propriétaire, test sur données fictives, désactivation possible. Si l'ajout change coût, sécurité, confidentialité ou comportement, demander l'arbitrage de la personne responsable du projet. Ne pas installer « la totale » d’un coup : la totalité est un **catalogue de possibilités** activées au cas par cas.

**Après activation**, vérifier concrètement que l'outil est détecté dans l'assistant choisi, qu'une opération fictive fonctionne, et que les droits correspondent à la fiche. Noter date, version, résultat et moyen de retrait dans `projet/DECISIONS.md`. Si la vérification échoue, laisser la capacité désactivée et poursuivre par une solution simple quand elle existe.

**Séquence pratique par capacité :** détecter la fonction déjà native → montrer le besoin et l’alternative → obtenir l’arbitrage nécessaire → effectuer l’installation autorisée depuis la source officielle → vérifier la détection → tester sur données fictives → noter la version et la procédure de retrait. Si une étape échoue, consigner le blocage et proposer un chemin sans cette capacité.
