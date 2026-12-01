# Petit glossaire

| Mot | Sens simple | Exemple |
|---|---|---|
| Assistant / agent | Logiciel qui lit une demande et peut utiliser des outils selon ses permissions | Claude Code inspecte un dossier puis propose un changement |
| Modèle | Moteur qui produit les réponses de l'assistant | Changer de modèle peut modifier coût et comportement |
| Contexte | Informations disponibles pendant la séance | Brief, fichiers lus, messages récents |
| Prompt | Demande adressée à l'assistant | « Vérifie ce formulaire sur mobile » |
| Skill | Procédure réutilisable chargée pour une tâche | `validation` relit un plan |
| Sous-agent | Agent chargé d'une mission limitée | Relecture indépendante d'une livraison |
| Plugin | Paquet d'extensions pour un outil | Peut fournir Skills, agents, hooks ou MCP |
| MCP | Protocole qui permet à l'assistant d'utiliser un service | Lire un dépôt ou interroger n8n |
| Hook | Action déclenchée à un moment précis | Bloquer une commande dangereuse avant exécution |
| Dépôt Git | Historique de fichiers et de changements | Retrouver la version validée |
| Commit | Point enregistré dans cet historique | Lot « formulaire testé » |
| Front-end | Partie visible et utilisable dans le navigateur | Page d'accueil et formulaire |
| HTML | Organisation du contenu d'une page | Titre, paragraphe et bouton |
| CSS | Règles d'apparence de la page | Couleurs, espaces et disposition mobile |
| JavaScript / `.js` | Langage qui ajoute des comportements | Ouvrir un menu ou vérifier un champ |
| Back-end | Logique qui s'exécute hors du navigateur | Vérifier une réservation sur un serveur |
| Base de données | Espace structuré qui conserve les informations | Comptes ou réservations |
| Supabase | Fournisseur possible de base PostgreSQL et de services associés | Conserver des réservations si le projet en a besoin |
| Hébergement | Service qui rend le site accessible | Prévisualisation ou production |
| Vercel / Cloudflare Pages | Exemples de plateformes d'hébergement web | Montrer une prévisualisation d'un site |
| Domaine / DNS | Adresse lisible et réglages qui la dirigent vers le site | `exemple.fr` |
| OVHcloud | Exemple de fournisseur de domaine et de DNS | Gérer la zone DNS d'un domaine dont il a la charge |
| API | Porte d'échange entre logiciels | Une application demande un résultat à un service IA |
| Variable d'environnement | Valeur fournie au programme hors du code | Adresse d'un service ; une clé doit rester secrète |
| Dashboard | Écran d'indicateurs pour suivre ou décider | Demandes reçues ce mois-ci |
| KPI | Indicateur relié à un objectif | Taux de demandes qualifiées |
| Recette | Vérification par le client des usages promis | Le client teste la prise de rendez-vous |
| Maintenance | Surveillance, correction et mise à jour dans la durée | Alerte si le formulaire ne fonctionne plus |
| n8n | Outil pour relier des étapes et des services | Formulaire → vérification → notification |

Si un nouveau terme apparaît dans un projet, l'expliquer dans la conversation avant de l'utiliser comme une décision acquise.
