# Agents et sous-agents

Un agent principal garde la responsabilité du projet et des décisions de la personne responsable du projet. Un sous-agent reçoit une mission bornée et renvoie une synthèse avec preuves ; il n'obtient pas automatiquement l'autorisation d'écrire, d'installer ou de transmettre.

| Rôle | Quand l'utiliser | Résultat attendu | Limite |
|---|---|---|---|
| Recherche de sources | Une question précise exige plusieurs pages ou fichiers | Faits, liens, dates, incertitudes | Lecture seule ; pas de copie de supports privés |
| Revue de qualité | Un plan ou un lot est prêt à contrôler | Écarts classés par gravité, preuves et risques | Ne valide pas à la place de la personne responsable du projet |
| Revue de livraison | Dossier client prêt à relire | Manques sur accès, recette, coûts et reprise | N'envoie rien au client |

Déléguer seulement si cela économise réellement du contexte ou permet une revue indépendante. Pour des tâches parallèles, isoler les fichiers ou branches, indiquer le responsable de chaque lot et réunir les résultats avant validation. Les agents consomment aussi du temps et des tokens ; le nombre n'est pas un objectif.

Les adaptateurs Claude Code sont dans `.claude/agents/` et ceux d'OpenCode dans `.opencode/agents/`. Codex et OpenChamber peuvent utiliser ces rôles comme consignes de délégation selon leurs capacités installées. Vérifier les permissions effectives avant usage.
