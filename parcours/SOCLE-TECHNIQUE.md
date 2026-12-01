# Parcours guidé : de la page au site publié

Utiliser cette fiche **après le profil du projet et avant le plan de construction**. L'assistant guide la personne responsable du projet une étape à la fois : expliquer le but, traduire le mot technique, poser une question simple, donner un exemple adapté, attendre la réponse, puis noter la décision ou « à confirmer ». Pour un projet existant, relever les choix déjà présents avant de proposer un changement.

## Étape 1 — Ce que voit le visiteur : le front-end

**But** : dessiner le parcours et la page. Le *front-end* est la partie visible dans le navigateur. **HTML** organise le contenu, **CSS** règle l'apparence et **JavaScript** (`.js`) ajoute des comportements. Ils peuvent être écrits directement ou produits par un outil de développement ; l'assistant montre toujours quels fichiers portent ces rôles.

**Question de l'assistant** : « Que doit voir et pouvoir faire le visiteur sur la première page ? » Pour une landing page simple : titre, explication, preuve et bouton de contact. Prévoir d'emblée un rendu responsive pour téléphone, tablette et ordinateur, quel que soit leur système. Vérifier que le texte est compréhensible, que le bouton fonctionne et que la page reste lisible au clavier et au toucher. Une page sans interaction complexe peut ne nécessiter aucun JavaScript.

## Étape 2 — Ce qui doit se passer hors du navigateur : le back-end

**But** : décider si une logique exécutée côté serveur est nécessaire. Le *back-end* reçoit des demandes, applique des règles et peut parler à d'autres services. Une *API* est une porte d'échange entre logiciels.

**Question** : « Le site doit-il garder une clé secrète, vérifier une règle importante, envoyer un message ou traiter un paiement ? » Si oui, comparer un back-end, une fonction serveur ou un service spécialisé. Un simple bouton vers une adresse courriel ne justifie pas à lui seul un back-end. Ne jamais mettre une clé secrète serveur dans le code envoyé au navigateur.

## Étape 3 — Ce qui doit être conservé : la base de données

**But** : décider si des données doivent survivre à la fermeture du navigateur ou être partagées entre utilisateurs. Une *base de données* conserve des informations structurées.

**Question** : « Quelles données faut-il garder, qui peut les voir, les modifier et les supprimer, et pendant combien de temps ? » Si rien n'est à conserver, noter « base non nécessaire ». Pour des comptes, réservations ou historiques, comparer les options selon accès, sauvegarde, export, région, coût et propriétaire. **Supabase** est une option fondée sur PostgreSQL, avec d'autres services possibles ; son choix demande une décision de projet. Pour les tables exposées par son API, vérifier les droits et les règles RLS avec des comptes de test distincts.

## Étape 4 — Où tester avant d'ouvrir au public : l'hébergement

**But** : faire fonctionner une prévisualisation fidèle au projet. L'*hébergeur* met les fichiers ou fonctions à disposition. **Vercel** et **Cloudflare Pages** sont des exemples à comparer selon le type de code, les fonctions, les variables d'environnement, les accès, les limites, les coûts et la reprise possible. Aucun des deux n'est choisi par défaut.

**Question** : « Qui possédera le compte d'hébergement et quel budget récurrent est acceptable ? » Préparer l'option pendant la conception ; connecter le service seulement au lot de prévisualisation approuvé. Vérifier le site, ses erreurs et les données fictives sur cette prévisualisation. Certaines intégrations Git peuvent déclencher un déploiement à chaque push : contrôler leur configuration avant de relier un dépôt.

## Étape 5 — Quelle adresse pour le site : domaine et DNS

**But** : relier une adresse lisible à l'hébergement après validation de la prévisualisation. Le *domaine* est le nom, par exemple `exemple.fr`. Le *DNS* est l'aiguillage vers le bon service. **OVHcloud** peut vendre le domaine et/ou gérer la zone DNS ; la zone active peut aussi être chez un autre fournisseur.

**Question** : « Qui possède le domaine, où sont ses serveurs DNS actifs, et faut-il une adresse personnalisée dès maintenant ? » Relever les enregistrements existants, notamment ceux du courrier, avant de préparer un changement. Tester l'adresse et HTTPS après une modification autorisée. Prévoir le retour arrière. Ni achat, ni modification DNS, ni publication en production sans décision explicite de la personne responsable du projet.

## Ce que l'assistant remet avant la construction

Une fiche courte dans `projet/DECISIONS.md` : choix existants ou proposés, options écartées et raison, données exposées, comptes propriétaires, coût connu ou « à confirmer », vérifications et décision de la personne responsable du projet. Dans `projet/PLAN.md`, séparer les lots **interface**, **logique/données si nécessaires**, **prévisualisation**, **mise en ligne si autorisée**. Si l'utilisateur ne sait pas répondre, proposer un petit exercice ou une maquette fictive ; ne jamais transformer l'incertitude en choix implicite.

Références officielles consultées le 27 novembre 2026 : [MDN, apprendre HTML/CSS/JavaScript](https://developer.mozilla.org/en-US/docs/Learn_web_development), [Supabase, base de données](https://supabase.com/docs/guides/database/overview) et [RLS](https://supabase.com/docs/guides/database/postgres/row-level-security), [Vercel, environnements](https://vercel.com/docs/deployments/environments), [Cloudflare Pages, domaines](https://developers.cloudflare.com/pages/configuration/custom-domains/) et [OVHcloud, zone DNS](https://docs.ovhcloud.com/fr/guides/web-cloud/domains/dns-zone-edit). Revérifier versions, conditions et prix avant un projet réel.
