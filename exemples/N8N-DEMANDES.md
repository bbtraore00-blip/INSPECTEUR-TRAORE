# Exemple fictif : trier des demandes avec n8n

## 1. `/start` et brief

**Situation :** une équipe copie manuellement des demandes dans un tableau. **But :** repérer les demandes complètes et éviter les doublons. **Succès observable :** une demande valide passe une seule fois ; une demande incomplète est signalée sans créer de dossier. **Données :** nom, objet et identifiant de demande fictifs au prototype. Aucun compte ni donnée réelle n'est requis au premier lot.

L'interface web, le back-end personnalisé, la base et le dashboard ne sont pas nécessaires au départ. n8n est activé uniquement pour ce besoin. Lire [les procédures d'activation](../integrations/PROCEDURES.md) avant import ; les connexions à un formulaire, un tableau et une messagerie seront des lots séparés soumis aux permissions et aux coûts.

## 2. `/plan` : lot 1

**Résultat :** workflow importable qui classe trois événements fictifs sans connexion externe.

| Tâche | Fait quand | Preuve attendue |
|---|---|---|
| Importer le modèle | Les nœuds sont reconnus par la version n8n choisie | Capture ou journal d'import |
| Tester les données | Valide, incomplet et doublon donnent chacun un état attendu | Sortie des trois cas |
| Revoir la sécurité | Aucun identifiant ou secret n'est présent dans le JSON | Inspection du fichier et des permissions |

Le [modèle JSON original](../integrations/exemples-n8n/tri-demandes-fictives.json) sert de point de départ. Sa syntaxe est vérifiée dans ce dépôt ; **l'import et l'exécution dans n8n doivent être vérifiés dans l'environnement choisi**. `/validation` du plan, décision de la personne responsable du projet, `/execution`, puis `/validation` du résultat restent nécessaires.

## 3. Suite conditionnelle

Connecter un vrai formulaire, écrire dans un tableau et notifier une personne sont trois décisions distinctes. Définir propriétaire des comptes, moindre permission, traitement des erreurs, doublons sur plusieurs exécutions et durée de conservation. Tester une panne de service avant activation. L'envoi réel à un tiers et la mise en production exigent la relecture et l'approbation de la personne responsable du projet.
