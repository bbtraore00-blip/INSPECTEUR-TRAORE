# Quatre façons d'utiliser le même cadre

Ces exemples sont fictifs. Ils montrent le choix des modules, pas une architecture imposée.

## 1. Artisan : page de présentation

**But** : obtenir des demandes qualifiées. Parcours de base : `LANDING-PAGE`. Ajouter `CHIFFRAGE-FACTURATION` seulement si une prestation payante est convenue, et `LIVRAISON-CLIENT` seulement si une remise au client est prévue. Commencer avec une page, des textes validés et un moyen de contact. Le formulaire, les mesures d'audience et le nom de domaine sont des décisions à confirmer. Preuves : compréhension de l'offre par un visiteur, test mobile et clavier, demande fictive reçue si un formulaire existe. Aucun dashboard interne nécessaire si une mesure simple suffit.

## 2. Association : application de réservation

**But** : éviter les doubles réservations. Parcours : `WEBAPP` + `DASHBOARD` si un suivi des places aide réellement. Données : comptes et réservations, donc droits d'accès et sauvegarde à concevoir. Preuves : réservation acceptée, créneau plein refusé, rôle non autorisé bloqué, restauration testée. La propriété de la base et de l'hébergement est définie avant livraison.

## 3. Cabinet : traitement automatique de demandes

**But** : réduire une saisie répétitive. Parcours : `N8N` + `WEBAPP` seulement si une interface est nécessaire. Commencer par un schéma de flux et des données fictives. Choisir un modèle n8n après revue de sa provenance et de ses permissions. Preuves : événement normal, invalide, répété et panne de service. L'envoi d'un document ou d'un courriel au client reste soumis à approbation.

## 4. Entreprise : reprise d'un ancien site

**But** : corriger et faire évoluer sans perte. Parcours : `REPRISE-EXISTANT` puis `LANDING-PAGE` ou `WEBAPP` selon l'état observé. Faire d'abord un inventaire, une sauvegarde et un test de parcours. Comparer correction, modernisation progressive et refonte. Preuves : comportement avant/après, non-régression, coûts et plan de retour arrière.

Dans chaque cas, `prime` reprend l'état, `validation` examine le plan, `execution` réalise un lot approuvé, `close` prépare la suite et `livrer` organise la remise. Les Skills spécialisés ne sont chargés que si le cas les demande.
