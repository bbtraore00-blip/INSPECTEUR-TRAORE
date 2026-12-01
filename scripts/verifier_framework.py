#!/usr/bin/env python3
"""Vérifie les invariants de base du modèle et, éventuellement, de son ZIP."""

from __future__ import annotations

import argparse
from pathlib import Path
import re
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "AGENTS.md",
    "CLAUDE.md",
    "COMMENCER-ICI.md",
    "ESSAI-DEBUTANT.md",
    "MODES.md",
    "README.md",
    "PARCOURS-UNIVERSEL.md",
    "TESTER-UN-PROJET.md",
    "GUIDE-UTILISATEUR.md",
    "MODE-GUIDE.md",
    "METHODE.md",
    "QUALITE.md",
    "SECURITE.md",
    "COMPATIBILITE-ENVIRONNEMENTS.md",
    ".github/workflows/verifier-secrets.yml",
    ".env.example",
    ".gitignore",
    ".agents/skills/start/SKILL.md",
    ".agents/skills/plan-projet/SKILL.md",
    ".agents/skills/challenge/SKILL.md",
    ".agents/skills/init/SKILL.md",
    ".claude/skills/start/SKILL.md",
    ".claude/skills/plan-projet/SKILL.md",
    ".claude/skills/challenge/SKILL.md",
    ".opencode/commands/start.md",
    ".opencode/commands/init.md",
    "parcours/SOCLE-TECHNIQUE.md",
    "projet/BRIEF.md",
    "projet/STATUT.md",
    "modele-projet/BRIEF.md",
    "modele-projet/STATUT.md",
    "modele-projet/COUTS.md",
    "projet/COUTS.md",
    "integrations/PROCEDURES.md",
    "integrations/exemples-n8n/tri-demandes-fictives.json",
    "exemples/INDEX.md",
    "exemples/LANDING-ARTISAN.md",
    "exemples/WEBAPP-RESERVATION.md",
    "exemples/N8N-DEMANDES.md",
    "exemples/REPRISE-SITE.md",
    "scripts/nouveau_projet.py",
    "scripts/scan_secrets_ci.py",
)


def check() -> list[str]:
    errors = [f"Manquant : {name}" for name in REQUIRED if not (ROOT / name).is_file()]
    secret_workflow = (ROOT / ".github/workflows/verifier-secrets.yml").read_text(encoding="utf-8")
    for required in (
        "permissions:\n  contents: read",
        "fetch-depth: 0",
        "os: [ubuntu-24.04, windows-2022, macos-15]",
        "run: python scripts/scan_secrets_ci.py",
    ):
        if required not in secret_workflow:
            errors.append("Workflow multi-système de scan Gitleaks incomplet")
    framework_workflow = (ROOT / ".github/workflows/verifier-framework.yml").read_text(encoding="utf-8")
    if "os: [ubuntu-24.04, windows-2022, macos-15]" not in framework_workflow:
        errors.append("Workflow de validation absent d'un système pris en charge")
    scanner_script = (ROOT / "scripts/scan_secrets_ci.py").read_text(encoding="utf-8")
    for required in (
        'VERSION = "8.30.1"',
        '"linux_x64": "551f6fc83ea457d62a0d98237cbad105af8d557003051f41f3e7ca7b3f2470eb"',
        '"windows_x64": "d29144deff3a68aa93ced33dddf84b7fdc26070add4aa0f4513094c8332afc4e"',
        '"windows_arm64": "b95f5e4f5c425cedca7ee203d9afd29597e692c4924a12ed42f970537c72cc0f"',
        '"git", "--redact", "--no-banner", "--log-level"',
    ):
        if required not in scanner_script:
            errors.append("Scanner Gitleaks absent, non vérifié ou sortie non masquée")
    for skill in sorted((ROOT / ".agents/skills").glob("*/SKILL.md")):
        body = skill.read_text(encoding="utf-8")
        front = re.match(r"\A---\n(.*?)\n---\n", body, re.S)
        if not front:
            errors.append(f"Frontmatter manquant : {skill.relative_to(ROOT)}")
            continue
        if not re.search(rf"(?m)^name:\s*{re.escape(skill.parent.name)}\s*$", front.group(1)):
            errors.append(f"Nom incorrect : {skill.relative_to(ROOT)}")
        if not re.search(r"(?m)^description:\s*\S+", front.group(1)):
            errors.append(f"Description manquante : {skill.relative_to(ROOT)}")
        if "MODE-GUIDE.md" not in body:
            errors.append(f"Mode guidé absent : {skill.relative_to(ROOT)}")
    for link in (ROOT / ".claude/skills").iterdir():
        if not link.exists():
            errors.append(f"Skill Claude brisé : {link.relative_to(ROOT)}")
    ignored = (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
    for pattern in (".env", ".mcp.json", "MEMORY.md", "PROGRESSION.md", "private/"):
        if pattern not in ignored:
            errors.append(f"Exclusion Git absente : {pattern}")
    return errors


def check_zip(path: Path) -> list[str]:
    errors: list[str] = []
    with ZipFile(path) as archive:
        if archive.testzip() is not None:
            errors.append("Archive ZIP illisible")
        names = set(archive.namelist())
        prefix = "framework-projets-ia/"
        for name in REQUIRED:
            if prefix + name not in names:
                errors.append(f"Absent du ZIP : {name}")
        for name in names:
            rel = name.removeprefix(prefix)
            if rel in {".env", ".mcp.json"} or rel.startswith("private/"):
                errors.append(f"Fichier privé dans le ZIP : {rel}")
        memory = archive.read(prefix + "MEMORY.md").decode("utf-8")
        if "Préférences confirmées" in memory:
            errors.append("Mémoire personnelle recopiée dans le ZIP")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, help="ZIP à vérifier en plus du dossier")
    args = parser.parse_args()
    errors = check()
    if args.archive:
        errors.extend(check_zip(args.archive))
    if errors:
        for error in errors:
            print("ERREUR :", error)
        return 1
    print("OK : structure, Skills et exclusions contrôlés" + (" ; archive contrôlée" if args.archive else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
