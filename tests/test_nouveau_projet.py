"""Exerce le vrai script de copie sans écrire dans le dépôt modèle."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/nouveau_projet.py"


class NouveauProjetTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory(prefix="framework-projets-ia-test-")
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.destination = self.base / "projet-neuf"

    def run_script(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_dry_run_ne_cree_rien(self) -> None:
        result = self.run_script("--dry-run", str(self.destination))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("aucun fichier créé", result.stdout)
        self.assertFalse(self.destination.exists())

    def test_refuse_dossier_existant_sans_le_modifier(self) -> None:
        self.destination.mkdir()
        marker = self.destination / "ne-pas-ecraser.txt"
        marker.write_text("intact", encoding="utf-8")
        result = self.run_script(str(self.destination))
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(marker.read_text(encoding="utf-8"), "intact")
        self.assertEqual(sorted(path.name for path in self.destination.iterdir()), [marker.name])

    def test_copie_neuve_cree_fiches_et_exclut_donnees_privees(self) -> None:
        result = self.run_script(str(self.destination))
        self.assertEqual(result.returncode, 0, result.stderr)
        for name in (
            "AGENTS.md", "CLAUDE.md", "COMMENCER-ICI.md", "COMPATIBILITE-ENVIRONNEMENTS.md", ".env.example",
            "projet/PROFIL.md", "projet/PLAN.md", "projet/COUTS.md", "MEMORY.md", "PROGRESSION.md",
        ):
            self.assertTrue((self.destination / name).is_file(), name)
        for name in (".git", ".env", ".mcp.json", "private", "memory"):
            self.assertFalse((self.destination / name).exists(), name)
        self.assertIn("Mode confirmé : express / accompagné / à confirmer", (self.destination / "projet/PROFIL.md").read_text(encoding="utf-8"))
        self.assertIn("ne demande pas de choisir", (self.destination / "COMPATIBILITE-ENVIRONNEMENTS.md").read_text(encoding="utf-8"))
        profile = (self.destination / "projet/PROFIL.md").read_text(encoding="utf-8")
        self.assertIn("débutant / intermédiaire / expert / je ne sais pas encore", profile)
        self.assertIn("aucune activation payante", profile)
        costs = (self.destination / "projet/COUTS.md").read_text(encoding="utf-8")
        self.assertIn("aucun compte payant", costs)
        self.assertIn("Source officielle et date", costs)
        self.assertIn("Mémoire personnelle locale", (self.destination / "MEMORY.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
