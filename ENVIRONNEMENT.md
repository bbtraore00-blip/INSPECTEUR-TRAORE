# Variables d'environnement et `.env`

Le framework prévoit un **`.env` local, seulement lorsqu'un projet en a besoin**. Ce fichier peut contenir des clés et reste exclu de Git par `.gitignore`. Le dépôt contient `.env.example`, sans valeur secrète, pour documenter les noms de variables nécessaires au projet.

## Utilisation

1. Choisir la technologie et les services du projet, puis nommer uniquement les variables réellement utilisées.
2. Inscrire ces noms dans `.env.example` avec des valeurs fictives ou vides. Ne jamais y mettre de vraie clé.
3. Créer localement `.env` à partir du modèle et renseigner les valeurs dans un environnement sûr. Le script `nouveau_projet.py` ne recopie jamais un `.env` existant.
4. Configurer séparément les variables de prévisualisation et de production dans l'hébergeur autorisé. Vérifier leur présence sans afficher leur valeur dans les journaux.
5. Documenter dans `projet/DECISIONS.md` le propriétaire du service, le rôle de la variable et le coût éventuel, sans copier la valeur secrète.

Une variable exposée au navigateur n'est pas un secret : selon la technologie, les préfixes publics comme `VITE_`, `NEXT_PUBLIC_` ou `PUBLIC_` peuvent intégrer sa valeur au code client. Les clés privées doivent rester côté serveur ou dans un coffre adapté. Un `.env` ne crée pas automatiquement une connexion MCP, n8n ou un déploiement.

Avant tout commit, vérifier que `.env`, `.env.local`, `.env.production`, les clés et les fichiers de configuration locale ne figurent pas dans les fichiers suivis. Si un secret a été envoyé à GitHub par erreur, le retirer du dépôt ne suffit pas : il faut aussi le révoquer ou le remplacer.
