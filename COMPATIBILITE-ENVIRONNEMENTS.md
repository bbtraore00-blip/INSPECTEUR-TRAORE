# Utiliser le framework dans n'importe quel environnement

## Pas de choix de système au démarrage

Le parcours et les fiches restent les mêmes, quel que soit l'appareil. L'assistant s'adapte automatiquement aux capacités déjà disponibles : accès aux fichiers, terminal, navigateur, dépôt distant, tests et permissions. Il ne demande pas de choisir Mac, Android, iOS, Windows ou Linux pour commencer.

Il ne prétend pas avoir accès à un outil qu'il ne voit pas. Il explique une différence de système uniquement lorsqu'elle change l'action concrète, puis sélectionne la commande ou la voie adaptée sans demander à la personne de choisir un système.

## Continuer sans bloquer la personne

- Si l'assistant peut lire et modifier le dépôt depuis l'environnement actuel, il suit le parcours normal et vérifie les possibilités disponibles.
- Si l'environnement ne permet que de lire ou discuter, il peut quand même qualifier le besoin, préparer le brief, comparer les choix et rédiger le plan. Il note dans `projet/STATUT.md` les actions locales qui restent à exécuter et leur preuve attendue.
- Pour le code ou les tests qui ne peuvent pas être exécutés sur l'appareil actuel, utiliser une connexion ou un environnement distant déjà disponible, si la personne l'autorise et si ses coûts et transferts de données sont acceptables. Ne pas imposer de service payant.
- Si aucun environnement d'exécution n'est disponible, ne pas déclarer les changements ou tests comme faits. Préparer le relais et garder la prochaine action claire ; le reste du parcours peut avancer.
- Ne jamais demander un mot de passe, un jeton ou un cookie dans la conversation. La personne effectue elle-même les connexions et autorisations.

Android, iPhone et iPad peuvent servir à suivre le parcours dans un assistant ou un navigateur compatible ; le lancement de scripts locaux dépend de l'environnement réellement fourni par l'application. La CI du dépôt fonctionne à distance et ne nécessite pas que le téléphone exécute ces scripts.

## Ordinateur et commandes

Sur macOS, Windows ou Linux, détecter le terminal, les outils et le dossier accessibles, puis choisir les commandes compatibles. Les scripts Python du framework n'emploient pas de dépendance ajoutée pour leurs contrôles de base. Le scanner Gitleaks sélectionne une archive officielle adaptée à macOS, Windows ou Linux et vérifie son empreinte avant exécution ; il la garde dans un dossier temporaire.

Si la personne doit exécuter une commande Terminal ou PowerShell, toujours donner une commande complète qui commence par le `cd` vers le dossier exact du projet. Expliquer d'abord ce que la commande fait ; ne pas supposer que son Terminal est déjà ouvert au bon endroit.

## Applications créées avec le framework

Pour un site ou une application web, la mise en page responsive est le choix par défaut : une même interface doit rester utilisable sur un petit écran tactile, une tablette et un écran large, sans imposer un système d'exploitation.

Repères de vérification de départ (à élargir selon le projet) :

| Vue | Largeur de référence | Contrôles utiles |
|---|---:|---|
| Petit écran de téléphone | 320–390 px | Texte lisible, boutons tactiles, formulaire utilisable, aucun défilement horizontal. |
| Tablette ou petit ordinateur | 768 px | Navigation et colonnes adaptées, contenu ni tassé ni étiré. |
| Ordinateur large | 1280 px et plus | Hiérarchie, largeur de lecture, menus et espaces vérifiés. |

Ces dimensions sont des repères de test, pas une liste d'appareils à sélectionner ni une promesse de compatibilité avec chaque modèle existant. Vérifier au moins les vues étroite et large ; ajouter tablette, orientation, navigateur ou OS si les usages et fonctions du projet le justifient. Pour une application native ou une fonction dépendant réellement d'un OS, identifier cette contrainte au moment où elle devient pertinente.

La simulation d'écran dans Playwright peut prouver la mise en page et des interactions dans les navigateurs testés. Elle ne prouve pas le fonctionnement sur chaque téléphone physique, chaque OS ou chaque version de navigateur. Noter précisément le moteur, la taille de vue, l'environnement et les limites ; ne jamais généraliser au-delà des preuves.
