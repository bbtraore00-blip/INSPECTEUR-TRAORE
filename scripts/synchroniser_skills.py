#!/usr/bin/env python3
"""Synchronise les Skills Claude avec leur source portable .agents/skills."""

from __future__ import annotations

import argparse
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / ".agents/skills"
TARGET = ROOT / ".claude/skills"
# Claude Code possède déjà /init ; le Skill portable garde ce nom pour les autres outils.
CLAUDE_NATIVE = {"init"}


def differences(write: bool = False) -> list[str]:
    source = {path.parent.name: path for path in SOURCE.glob("*/SKILL.md")}
    target = {path.parent.name: path for path in TARGET.glob("*/SKILL.md")}
    errors: list[str] = []
    for name, path in sorted(source.items()):
        if name in CLAUDE_NATIVE:
            if name in target:
                errors.append(f"Commande Claude native dupliquée : {name}")
            continue
        destination = TARGET / name / "SKILL.md"
        if not destination.is_file() or destination.read_bytes() != path.read_bytes():
            if write:
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_bytes(path.read_bytes())
            else:
                errors.append(f"Skill Claude désynchronisé : {name}")
    for name in sorted(target.keys() - source.keys()):
        errors.append(f"Skill Claude sans source portable : {name}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Copier les Skills portables vers Claude")
    args = parser.parse_args()
    errors = differences(write=args.write)
    for error in errors:
        print("ERREUR :", error)
    if errors:
        return 1
    print("OK : Skills Claude synchronisés (sauf /init natif)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
