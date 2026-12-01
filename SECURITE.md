# Sécurité et confidentialité

## Classer le risque

**Simple** : contenu public sans compte ni donnée sensible. **Renforcé** : formulaire, accès client, automatisation externe ou données métier. **Sensible** : données privées, rôles multiples, paiements, décisions importantes ou exposition publique étendue. Cette classification guide la profondeur des contrôles ; la personne responsable du projet confirme les choix qui changent l'exposition ou le coût.

## Contrôles de base

1. Inventorier les données, leurs propriétaires, les accès et les services externes.
2. Accorder aux agents, plugins et MCP le minimum de permissions nécessaires. Examiner leur provenance, licence, version et actions avant activation.
3. Garder les secrets dans un coffre ou des variables d'environnement non versionnées ; ne pas les coller dans des prompts ou rapports. Suivre `ENVIRONNEMENT.md` pour `.env` et `.env.example`.
4. Utiliser des données de test fictives pour les essais et captures.
5. Vérifier les entrées, les droits d'accès, les erreurs et les journaux selon l'architecture choisie.
6. Préparer sauvegarde, restauration, surveillance et révocation des accès lorsque le service les requiert.
7. Bloquer toute publication ou transmission tant que `QUALITE.md` n'est pas rempli et approuvé.

## Autorisations selon les conséquences

Une action se classe selon ce qu'elle peut causer, pas seulement selon qu'on peut l'annuler après coup. Un déploiement de test peut exposer des données ; un petit transfert peut déclencher un coût ou changer un accès.

| Conséquence possible | Exemples | Avant l'action |
|---|---|---|
| Coût ou engagement | Abonnement, API facturée, dépassement de quota, achat de domaine | Vérifier le tarif et le plafond ; obtenir le choix explicite du responsable. Une inconnue de prix bloque l'activation payante, pas la conception. |
| Données envoyées à un tiers | MCP, plugin, modèle distant, analytics, automatisation n8n | Expliquer quelles données partent, vers quel service et pourquoi ; obtenir l'accord avant d'envoyer des données privées ou client. |
| Exposition publique | Publication, déploiement même temporaire, DNS, partage de lien public | Vérifier les données et accès visibles, préparer une preuve et obtenir l'accord explicite avant publication. |
| Accès modifiés | OAuth, rôle, permission d'agent, clé ou compte partagé | Limiter les droits, dire ce qui change et qui pourra agir ; obtenir l'autorisation du propriétaire du compte. |
| Données supprimées ou remplacées | Suppression, migration, import réel, restauration | Vérifier la cible, préparer une sauvegarde restaurable, montrer le plan et obtenir l'accord explicite juste avant l'action. |
| Envoi à un client ou tiers | Livraison, courriel, rapport, transfert de dépôt | Préparer le contenu, faire relire et obtenir l'approbation explicite de l'expéditeur responsable. |

### Format d'alerte

> **À décider avant cette action** — Elle peut [conséquence]. Elle toucherait [service, données, accès ou coût]. Option sans action : [alternative]. Si un coût s'applique : [montant vérifié ou « inconnu » + source/date]. Dis-moi explicitement si tu autorises cette action.

Une phrase d'accord dans la conversation documente une décision, mais ne bloque pas techniquement un outil. Quand le produit permet un contrôle natif d'autorisation, configure-le au minimum nécessaire. Si le contrôle n'existe pas, arrêter avant l'action et demander l'intervention humaine requise.

## Détection de secrets dans Git

La CI utilise Gitleaks pour chercher des secrets connus dans l'historique accessible depuis la révision contrôlée lors du push ou de la pull request. Ce workflow ne garantit pas l'analyse des autres branches qui ne sont pas intégrées à cette révision. Le contrôle est une aide : il ne détecte pas tous les identifiants, ne révoque pas une clé et ne prouve pas qu'un dépôt n'a jamais été exposé.

- Le scanner officiel open source est fixé à une version publiée et son archive est vérifiée par SHA-256 avant exécution. La sortie est masquée ; aucun rapport n'est généré ni téléversé.
- La CI n'accorde que la lecture du dépôt. Aucun secret réel ou fictif n'est stocké dans les fichiers suivis pour tester le scanner.
- Le workflow récupère l'historique complet avec `fetch-depth: 0` pour permettre l'analyse de l'historique de la révision contrôlée, y compris les commits anciens après suppression d'un fichier.
- Les essais avec une valeur fictive se font dans un dépôt Git temporaire isolé, puis ce dossier est supprimé.
- Si une vraie clé est détectée : arrêter son usage, révoquer/renouveler auprès du fournisseur, examiner les journaux et l'exposition, puis nettoyer l'historique si nécessaire. Supprimer simplement le fichier ou ajouter un commit ne rend pas la clé sûre.
- Un passage vert ne remplace ni l'examen du `.gitignore`, ni les permissions minimales, ni les règles de la plateforme.

Consulter le [workflow de détection](.github/workflows/verifier-secrets.yml), son [script vérifiable](scripts/scan_secrets_ci.py) et les [références officielles Gitleaks](SOURCES.md).

Un fichier d'instructions n'est pas une barrière de sécurité. Les permissions de l'outil, les règles du dépôt, les protections de la plateforme et, si utile, les hooks doivent faire appliquer les interdictions techniques. Ne pas activer un hook qui envoie des données à un tiers sans examen et accord.
