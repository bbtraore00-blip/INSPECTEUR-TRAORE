#!/usr/bin/env python3
"""Copie le framework dans un nouveau dossier, sans écraser l'existant."""

from __future__ import annotations

import argparse
from pathlib import Path
import shutil
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description="Créer un nouveau projet depuis Framework Projets IA")
    parser.add_argument("destination", type=Path, help="Dossier à créer ; il ne doit pas exister")
    parser.add_argument("--dry-run", action="store_true", help="Afficher l'action sans écrire")
    args = parser.parse_args()

    source = Path(__file__).resolve().parents[1]
    destination = args.destination.expanduser().resolve()
    if destination.exists():
        parser.error(f"La destination existe déjà : {destination}")
    if destination == source or source in destination.parents:
        parser.error("La destination ne peut pas être dans le dossier source")

    print(f"Source : {source}\nDestination : {destination}")
    if args.dry_run:
        print("Simulation : aucun fichier créé")
        return 0

    def ignore(directory: str, names: list[str]) -> set[str]:
        current = Path(directory).resolve()
        excluded = {"__pycache__", ".DS_Store", ".git", ".env", ".mcp.json", "node_modules", "dist", "build", "coverage"}
        excluded.update(name for name in names if name.startswith(".env.") and name != ".env.example")
        if current == source:
            excluded.update({"MEMORY.md", "PROGRESSION.md", "projet", "private", "memory"})
        return excluded.intersection(names)

    shutil.copytree(source, destination, symlinks=False, ignore=ignore)
    shutil.copytree(source / "modele-projet", destination / "projet")
    (destination / "MEMORY.md").write_text(
        "# Mémoire personnelle locale\n\nPréférences, acquis et prochaine reprise, sans secret ni donnée client.\n",
        encoding="utf-8",
    )
    (destination / "PROGRESSION.md").write_text(
        "# Progression personnelle\n\n| Date | Compétence | Niveau 0–3 | Preuve | Prochaine pratique |\n"
        "|---|---|---:|---|---|\n",
        encoding="utf-8",
    )
    print("Projet créé. Ouvrir COMMENCER-ICI.md, puis lancer /start ou demander un démarrage guidé.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
