# Choisir le niveau d'accompagnement

L'assistant **propose** un mode et donne sa raison en une phrase. La personne le confirme **une fois au démarrage** ; elle peut le changer plus tard. Répondre « je ne sais pas » lance le mode accompagné pour la première étape, puis l'assistant réévalue avec les faits disponibles.

| Mode | Quand le proposer | Ce qui change |
|---|---|---|
| Express | Petit changement, faible risque, personne à l'aise avec les étapes | Besoin court, un lot, une preuve par contrôle pertinent ; pas de dossier commercial ou d'architecture inutile. |
| Accompagné | Débutant, périmètre flou, plusieurs composants, données privées ou risque accru | Mots expliqués, une question à la fois, plan et choix plus détaillés, points de reprise fréquents. |

**Dans les deux modes :** vérifier le besoin, protéger les secrets et données, limiter les permissions, tester le résultat, noter les risques non vérifiés et obtenir l'accord humain avant production ou transmission à un tiers. Si des données importantes existent, prévoir sauvegarde et restauration. Le mode express allège la longueur des documents et les questions déjà résolues, jamais ces contrôles.

Phrase de l'assistant : « Je propose le mode … parce que …. Cela change la profondeur des explications, pas les contrôles essentiels. Tu confirmes ou préfères l'autre mode ? » Après la réponse, noter le choix dans `projet/PROFIL.md` et avancer sans le redemander à chaque étape.
