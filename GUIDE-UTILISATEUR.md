# Mode d’emploi de l’Framework Projets IA

Pour commencer sans lire tout ce guide, ouvrir [COMMENCER-ICI.md](COMMENCER-ICI.md). Pour voir quatre parcours renseignés, ouvrir [exemples/INDEX.md](exemples/INDEX.md). Le cycle détaillé suit maintenant `plan-projet` → `validation` du plan → décision → `execution` → `validation` du résultat → `close`.

Ce guide explique le framework à une personne qui n’est pas développeuse. Il montre deux départs possibles : **un nouveau projet** et **un projet déjà existant**. Une landing page fictive pour un artisan sert d’exemple. Les étapes client, la facturation, n8n, les MCP et les plugins restent facultatifs.

## 1. Comprendre l’objet

Le framework est un **dossier de travail**, pas une application avec un bouton « Créer mon site ». Il contient une méthode, des modèles de fiches, des instructions pour l’assistant et des Skills. Un *Skill* est une procédure réutilisable. L’assistant propose et réalise les tâches autorisées ; la personne responsable du projet choisit le besoin, les coûts, les services, les risques acceptables et le moment de publier.

Son fil conducteur tient en six actions : **décrire → choisir → planifier → construire → vérifier → clore**. Le Skill `start` sert d'accueil guidé et propose le prochain geste. Si un client doit recevoir le résultat, on ajoute **recette → livraison → suivi**. Si une capacité ne sert pas le projet, on ne l’active pas.

## 2. Choisir le bon point de départ

| Situation | Première action | Instructions |
|---|---|---|
| Nouvelle idée | Créer une copie neuve du framework | `AGENTS.md` et `CLAUDE.md` sont déjà fournis ; on les adapte après le profil. |
| Site ou application existante | Ouvrir le dépôt existant et faire un inventaire en lecture seule | Dans Claude Code, si `CLAUDE.md` manque, `/init` crée une première version ; la relire et l’enrichir. Dans les autres assistants, utiliser le Skill portable `init` pour préparer `AGENTS.md` et l’adaptateur Claude si nécessaire. |

`AGENTS.md` est au **pluriel**. C’est le fichier de règles communes. `CLAUDE.md` est le fichier d’instructions lu par Claude Code. Dans ce framework, il importe `AGENTS.md`. La commande native `/init` de Claude Code ne remplace pas le travail de réflexion : elle déduit surtout des informations techniques du code. On ajoute ensuite le but du produit, le public, les usages, les règles récurrentes et les commandes de test vérifiées.

## 3. Démarrer une nouvelle landing page

Conserver le dossier d’origine comme **modèle maître**. Ouvrir un terminal dans ce dossier et lancer :

```sh
python3 scripts/nouveau_projet.py "/chemin/vers/ma-landing-page"
```

Remplacer le chemin par un dossier **qui n’existe pas encore**. Sur Windows, `py -3` peut remplacer `python3`. Le script refuse d’écraser un dossier existant. `--dry-run` permet de voir la source et la destination sans créer de fichier. Il ne lance aucune installation, ne recopie pas un ancien `.env` et crée une mémoire personnelle neuve.

Ouvrir ensuite **le nouveau dossier** dans Claude Code, Codex, OpenCode ou OpenChamber. Lancer `/start` dans Claude Code ou OpenCode ; dans Codex, sélectionner le Skill `start` ou essayer `$start`. Si l'outil ne reconnaît pas ce nom, premier message à copier :

> « Lis `AGENTS.md`, `DEMARRAGE.md` et `projet/PROFIL.md`. Explique-moi en français simple ce que tu as compris. Vérifie les Skills disponibles dans cet outil. Aide-moi à décrire ma landing page fictive sans construire pour le moment. »

Si une commande n’est pas reconnue, demander en toutes lettres « applique le Skill `nom` du dossier ». Les noms `/...` dépendent de l’assistant ; `COMPATIBILITE.md` indique les différences.

## 4. Remplir le profil

`projet/PROFIL.md` est la **fiche d’identité** du projet. Pour l’artisan fictif :

- Problème : ses clients ne comprennent pas rapidement son offre.
- Public : personnes de sa ville cherchant son service.
- Résultat attendu : lire l’offre puis cliquer sur « Demander un rendez-vous ».
- Contenu disponible : textes et images dont l’usage est autorisé.
- Données : aucune donnée privée si l’action est un simple lien ; à réévaluer si un formulaire est ajouté.
- Budget, délai, hébergement : « à confirmer » tant qu’aucun choix n’a été fait.
- Parcours : **Landing page**. Ne pas cocher Webapp, dashboard ou n8n sans besoin précis.

L’assistant peut aider à formuler chaque rubrique. Une inconnue reste visible ; on ne la remplit pas par une supposition. `projet/DECISIONS.md` conserve les choix et leurs raisons.

## 5. Choisir les capacités utiles

Lire `parcours/LANDING-PAGE.md`. C’est la liste des questions et vérifications propres à ce type de page. Les autres parcours s’ajoutent seulement s’ils servent le résultat : `WEBAPP` pour des fonctions avec logique et éventuellement comptes, `DASHBOARD` pour des indicateurs, `N8N` pour automatiser un flux, `REPRISE-EXISTANT` pour modifier un projet déjà créé, `LIVRAISON-CLIENT` pour remettre un projet à un client.

Les Skills du dossier n’impliquent **aucune installation de service externe**. Avant un MCP, plugin, sous-agent ou outil, lire `integrations/ACTIVATION-PROGRESSIVE.md` : pourquoi le projet en a besoin, quelle donnée sort, quelles permissions sont demandées, qui paie, comment tester et comment retirer l’accès. Une landing page simple peut se faire sans base de données, sans n8n et sans MCP.

**Parcours technique pour débutant** : ouvrir `parcours/SOCLE-TECHNIQUE.md` avec l'assistant et avancer dans l'ordre. D'abord comprendre ce que voient les visiteurs (front-end : HTML pour le contenu, CSS pour le style, JavaScript pour les interactions). Ensuite demander si le projet a besoin d'une logique hors du navigateur (back-end) ou de données conservées (base, éventuellement Supabase). Enfin préparer une prévisualisation chez un hébergeur possible (par exemple Vercel ou Cloudflare Pages), puis seulement l'adresse personnalisée et son DNS (éventuellement géré chez OVHcloud). À chaque étape, l'assistant pose **une question simple**, donne un exemple lié au projet et inscrit « non nécessaire » ou « à confirmer » quand c'est le cas.

## 6. Préparer un plan approuvé

Demander `brainstorm` si l’idée est encore floue. Demander `architect` si plusieurs composants doivent être reliés. Puis faire remplir `projet/PLAN.md` par **petits lots**. Exemple :

| Lot | Résultat attendu | Vérification |
|---|---|---|
| 1 | Structure et textes | Une personne comprend l’offre et trouve le bouton principal. |
| 2 | Mise en page | Mobile et ordinateur lisibles ; navigation utilisable au clavier. |
| 3 | Contenu final | Images autorisées, liens corrects, aucune promesse inventée. |

Pour une page avec formulaire ou une application, ajouter les lots nécessaires : destination des données, logique et droits d'accès, puis prévisualisation. Le domaine et le DNS viennent après vérification de cette prévisualisation, avec l'accord de la personne responsable du projet pour la publication.

Demander `validation` pour vérifier le plan, les risques, les coûts et les tests. L’avis de l’assistant n’est **pas** la décision humaine. Si un lot modifie le périmètre, les données, la sécurité ou le budget, faire arbitrer le choix avant `execution`.

## 7. Construire et vérifier un lot

Message conseillé :

> « Exécute seulement le lot 1 du plan approuvé. Montre les fichiers changés, le résultat visible et les tests réellement lancés. Note ce qui reste non vérifié. »

Revoir le résultat, corriger, puis passer au lot suivant. Pour une interface, vérifier le rendu mobile et ordinateur. Pour un formulaire, tester une entrée correcte, une erreur et la destination des données avec des valeurs fictives. Utiliser `QUALITE.md` pour marquer chaque critère **OK / À corriger / Non applicable / Non vérifié**. Un test annoncé mais non lancé reste « non vérifié ».

Le vrai `.env` est **local et facultatif**. Il sert seulement si le projet a des variables ou des clés. `.env.example` documente les noms sans secret ; `.gitignore` exclut le vrai `.env`. Suivre `ENVIRONNEMENT.md` avant de connecter un service.

## 8. Terminer selon le destinataire

**Projet personnel** : relire les résultats et limites, puis appliquer `close`. Ce Skill consigne l’état et la prochaine action. À la séance suivante, `prime` sert à reprendre. Aucun devis, aucune facture ni recette client n’est nécessaire.

**Mission client** : seulement si le contrat le prévoit, préparer `projet/RECETTE.md` et `projet/LIVRAISON.md` : scénarios convenus, accès, propriété des comptes, guide de prise en main, sauvegarde, coûts récurrents, limites et maintenance. `livrer` aide à préparer la remise ; il n’autorise pas à publier ou à envoyer au client sans relecture et accord explicites. `DEVIS.md` et `FACTURATION.md` sont des modèles facultatifs, à vérifier selon le pays et le contrat.

## 9. Reprendre un projet existant sans `CLAUDE.md`

Ne pas lancer le script de copie **dans** le dépôt existant. Ouvrir ce dépôt et vérifier sa structure, son historique, ses droits et ses commandes de test. Dans Claude Code, exécuter la commande **native** `/init` à la racine si `CLAUDE.md` manque ; elle fonctionne même si le Skill du framework n'a pas encore été ajouté. Relire le fichier généré : confirmer ce qui est vrai, ajouter le but du produit et les usages, puis retirer les suppositions. Lire `parcours/REPRISE-EXISTANT.md` dans une copie séparée du framework. Les Skills `start` et `init` ne sont **pas automatiquement disponibles** dans un dépôt tiers : leur adoption demande une copie contrôlée ou une installation explicite après examen des fichiers existants. Dans Codex ou OpenCode, on peut alors utiliser le Skill portable `init` pour créer ou adapter `AGENTS.md` et, si Claude Code sera utilisé, `CLAUDE.md`. Reconstituer ensuite le profil et le plan **sans remplacer le code existant**.

## 10. Expliquer le framework à quelqu’un d’autre

Une démonstration simple dure environ dix minutes : montrer le dossier maître, créer une copie fictive, ouvrir `AGENTS.md`, remplir trois champs du profil, montrer un plan à deux lots, expliquer la validation, puis montrer `close` et `prime`. Souligner que les branches commerciales et techniques sont facultatives.

Avant de **partager le dossier lui-même**, relire les règles personnalisées, les noms, chemins, mémoires, données client et références privées ; vérifier qu’aucun secret n’entre dans l’archive. Ne pas partager de vidéos, transcriptions ou supports privés sans autorisation. Vérifier les licences et conditions d’usage des éléments repris du kit public de Brice ou d’autres projets. Le présent dossier a été conçu d’abord pour un usage personnel ; sa diffusion mérite une revue séparée.
