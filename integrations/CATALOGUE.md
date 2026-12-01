# Catalogue d'outils, plugins et MCP

Une connexion est **inactive par défaut**. Avant activation : besoin, propriétaire, données accessibles, permissions minimales, licence, coût, provenance, version, mode de révocation et test sur données fictives. Un plugin peut regrouper Skills, agents, hooks ou MCP ; son installation demande la même revue.

| Famille | Usage possible | Point de contrôle |
|---|---|---|
| Navigateur / Playwright | Test visuel et parcours utilisateur | Pas de production ou donnée réelle sans accord ; conserver preuve |
| GitHub ou autre dépôt | Historique et collaboration | Dépôt au bon propriétaire ; droits limités ; push et fusion autorisés |
| Hébergeur et DNS | Prévisualisation, production, domaine | Coût, accès, variables, retour arrière et accord de publication |
| Base de données, ex. Supabase | Comptes et données | Droits par rôle, sauvegarde, région et coût |
| n8n | Automatisations et modèles | Destinataires, secrets, doublons, échecs et frais d'exécution |
| Stockage et documents | Fichiers client | Partage, durée de conservation et révocation |
| IA externe | Génération ou analyse | Données transmises, quota, coût et vérification des résultats |
| Analytics et monitoring | Mesure et alertes | Consentement applicable, minimisation et responsable des alertes |

## Fiche d'activation

- Projet et besoin précis :
- Outil, version, source officielle et licence :
- Compte propriétaire et responsable de la facture :
- Données lues, écrites ou envoyées :
- Permissions demandées et justification :
- Coût gratuit, payant ou inconnu ; plafond décidé :
- Test sur données fictives :
- Révocation et transfert :
- Approbation de la personne responsable du projet si l'accès, les données ou le coût changent :

Ne pas copier un `.mcp.json` contenant des secrets. Une variable d'environnement n'est sûre que si son stockage, sa transmission et ses droits sont eux-mêmes maîtrisés. Aucun serveur MCP, plugin ou modèle n'est installé par ce framework.
