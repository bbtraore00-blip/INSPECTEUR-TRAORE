# Essai technique du parcours — 28 novembre 2026

**Cas fictif :** Atelier Lune, petite page personnelle de réparation de vélos. Aucun compte, donnée collectée, achat, publication ou client réel.

| Étape | Action réalisée | Résultat observé |
|---|---|---|
| Copie neuve | `python3 scripts/nouveau_projet.py <dossier-neuf>` | Copie créée ; mémoire, secrets et historique Git du modèle non copiés. |
| Accueil | Lecture du Skill `start` et simulation de la réponse « idée neuve » | Le Skill oriente vers profil, mode et une prochaine action ; **détection réelle de `/start` dans un assistant non testée ici**. |
| Mode | Choix fictif « express », sans données privées | Profil court ; contrôles essentiels conservés. **Confirmation par un véritable utilisateur non testée ici**. |
| Besoin et plan | Profil, brief, lot et critères « Fait quand » remplis dans la copie | Une page statique suffit ; base, back-end, n8n et facturation classés non nécessaires. |
| Réalisation | Page HTML/CSS créée dans la copie | Exemple conservé dans [exemples/atelier-lune/index.html](exemples/atelier-lune/index.html). |
| Contrôle | Analyse HTML, trois services, balise viewport, lien fictif ; serveur HTTP local | Contrôles de contenu passés ; HTTP 200 et titre observés. Ce n'est pas un test visuel, clavier, lecteur d'écran ou Playwright. |
| Clôture | Recette et statut de la copie mis à jour | Prochaine action indiquée : revue visuelle et utilisateur si le projet devient réel. |

**Friction relevée :** le README précédent présentait plusieurs points d'entrée, des mentions obsolètes et aucune branche « je ne sais pas ». Ils ont été corrigés. Le test des liens locaux a d'abord détecté l'absence du présent rapport, puis a été relancé après sa création.

**Critère encore ouvert :** l'essai personnel de Moussa et la découverte effective de `/start` dans son assistant. Le parcours ne sera déclaré pleinement validé qu'après son retour. Les essais Playwright multi-navigateurs antérieurs ont été bloqués au lancement de ces navigateurs dans l'environnement de test ; ils ne sont pas comptés comme passés.

## Vérifications supplémentaires — 28 novembre 2026

Les contradictions entre les guides et le Skill `start` ont été corrigées : la question initiale figure maintenant dans le Skill, qui propose les deux modes de `MODES.md` et attend une confirmation avant de noter le choix comme décidé. La copie Claude des Skills est contrôlée contre la source `.agents/skills` ; l'exception `init` correspond à la commande native de Claude Code.

`python3 -m unittest discover -s tests -v` a réussi sur trois cas : simulation sans écriture, destination existante laissée intacte, copie neuve avec fiches et exclusions. `python3 scripts/verifier_framework.py`, `python3 scripts/verifier_liens.py` et `python3 scripts/synchroniser_skills.py` ont également réussi localement. Ces résultats vérifient les fichiers et le script, **pas** le comportement d'un assistant IA.

Cinq copies temporaires isolées ont ensuite été créées pour vérifier la présence des ressources de démarrage d'une page simple, d'une application privée, d'une automatisation, d'une livraison client et d'une reprise d'existant. Les cinq copies ont réussi et ne contenaient ni `.git` ni `.env`. Il s'agit d'un contrôle de **distribution des parcours**, sans application fonctionnelle, service externe ni client réel. Les contrôles d'accès, les événements n8n, la remise client et la compatibilité réelle des commandes restent **non vérifiés**.

La grille [ESSAI-DEBUTANT.md](ESSAI-DEBUTANT.md) prépare l'essai personnel de Moussa. Son résultat doit être ajouté ici après l'essai, sans remplacer un « non vérifié » par une réussite supposée.

## Contrôle local Gitleaks isolé — 29 novembre 2026

Le binaire officiel Gitleaks 8.30.1 a été téléchargé hors du dépôt et son archive macOS x64 validée avec l'empreinte publiée par le projet. Dans deux dépôts Git temporaires supprimés après l'essai, un motif de jeton synthétique a été détecté dans un ancien commit même après suppression du fichier ; sa valeur était absente de `stdout` et `stderr`. Un dépôt distinct sans secret a réussi. Les rapports temporaires ont été supprimés. Aucun faux secret n'a été écrit dans le dépôt du framework.

La première CI de scanner, sur Ubuntu, a réussi sur le commit `8c3b82d` : [scan Gitleaks](https://github.com/Housseinhaj/framework-projets-ia/actions/runs/46275382441) et [contrôles structurels](https://github.com/Housseinhaj/framework-projets-ia/actions/runs/46275382456). La matrice a ensuite été exécutée sur le commit `93ac872` : les contrôles du framework et Gitleaks ont réussi sur **Ubuntu 24.04, Windows 2022 et macOS 15** ([vérification du framework](https://github.com/Housseinhaj/framework-projets-ia/actions/runs/46277097986), [analyse des secrets](https://github.com/Housseinhaj/framework-projets-ia/actions/runs/46277097947)). L'essai temporaire avec faux motif reste fait en local pour ne jamais pousser une valeur de test.

Ces runners vérifient trois familles d'environnements de bureau. Ils ne sont pas un essai direct sur un téléphone Android ou iOS ; le guide explique comment poursuivre depuis une interface mobile quand l'exécution locale n'est pas disponible.

## Essai navigateur distant — 28 novembre 2026

Le [run GitHub Actions 46175826165](https://github.com/Housseinhaj/framework-projets-ia/actions/runs/46175826165), sur le commit `9468ae5060aefee7649c8aa2f5618676593533b8`, a créé une copie neuve pour chaque essai et servi l'exemple `Atelier Lune` localement sur le runner Ubuntu 24.04. Playwright 1.55.0 a exécuté **6 tests sur 6 avec succès** : Chromium, Firefox et WebKit, chacun en ordinateur (1280 × 800) et mobile (390 × 844). Aucun test n'a été ignoré ou classé instable.

Les contrôles exécutés : réponse HTTP 200, titre, trois services, destination du lien de contact fictif, navigation clavier jusqu'au lien, absence de débordement horizontal et absence d'erreur JavaScript de page. Six captures sont disponibles dans l'[artefact du run](https://github.com/Housseinhaj/framework-projets-ia/actions/runs/46175826165/artifacts/15276015266) jusqu'au 5 décembre 2026. Les captures ont été relues visuellement ; la page simple est lisible dans les six configurations, avec les services empilés sur mobile. Le lien est fictif et aucun courriel n'a été envoyé.

Le premier run distant, sur `ubuntu-latest` devenu Ubuntu 26.04 dans cet environnement, s'est arrêté à l'installation : Playwright 1.55.0 ne prenait pas en charge ce système. Le workflow manuel fixe désormais Ubuntu 24.04. Les échecs de lancement Playwright sur le Mac local demeurent des **blocages de cet environnement local** ; ils ne sont pas comptés comme échecs de la page et ne signifient pas que le framework est réservé au Mac ou à Linux. GitHub signale encore une dépréciation Node.js 20 pour `actions/upload-artifact@v4` ; le run réussit néanmoins.

**Portée de la preuve :** cet essai valide l'affichage et les interactions simples de l'exemple fictif dans les trois moteurs Playwright sur Linux. Il ne valide pas la reconnaissance de `/start` dans Claude Code, Codex, OpenCode ou OpenChamber, l'expérience réelle d'un débutant, un lecteur d'écran, Lighthouse, une application avec base de données, une automatisation n8n ou une livraison client. Ces sujets conservent le statut **non vérifié** jusqu'à un essai propre à chacun.
