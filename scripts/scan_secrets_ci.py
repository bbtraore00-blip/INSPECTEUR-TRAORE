#!/usr/bin/env python3
"""Télécharge temporairement le scanner officiel, vérifie son empreinte et scanne Git."""

from __future__ import annotations

import hashlib
import platform
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.error
import urllib.request
import zipfile
from pathlib import Path


VERSION = "8.30.1"
ASSET_SHA256 = {
    "darwin_x64": "dfe101a4db2255fc85120ac7f3d25e4342c3c20cf749f2c20a18081af1952709",
    "darwin_arm64": "b40ab0ae55c505963e365f271a8d3846efbc170aa17f2607f13df610a9aeb6a5",
    "linux_x64": "551f6fc83ea457d62a0d98237cbad105af8d557003051f41f3e7ca7b3f2470eb",
    "linux_arm64": "e4a487ee7ccd7d3a7f7ec08657610aa3606637dab924210b3aee62570fb4b080",
    "windows_x64": "d29144deff3a68aa93ced33dddf84b7fdc26070add4aa0f4513094c8332afc4e",
    "windows_arm64": "b95f5e4f5c425cedca7ee203d9afd29597e692c4924a12ed42f970537c72cc0f",
}


def release_target(system: str, machine: str) -> str:
    system = system.lower()
    machine = machine.lower().replace(" ", "")
    aliases = {
        "amd64": "x64",
        "x86_64": "x64",
        "x64": "x64",
        "aarch64": "arm64",
        "arm64": "arm64",
    }
    architecture = aliases.get(machine)
    target = {"darwin": "darwin", "linux": "linux", "windows": "windows"}.get(system)
    if target is None or architecture is None:
        raise ValueError(f"Environnement non pris en charge par le scan local : {system} {machine}")
    key = f"{target}_{architecture}"
    if key not in ASSET_SHA256:
        raise ValueError(f"Architecture momentanément non prise en charge : {system} {machine}")
    return key


def extract_binary(archive_path: Path, destination: Path, target: str) -> Path:
    if target.startswith("windows_"):
        binary_name = "gitleaks.exe"
        with zipfile.ZipFile(archive_path) as archive:
            with archive.open(binary_name) as source, destination.open("wb") as output:
                shutil.copyfileobj(source, output)
    else:
        binary_name = "gitleaks"
        with tarfile.open(archive_path, mode="r:gz") as archive:
            member = archive.getmember(binary_name)
            if not member.isfile() or Path(member.name).name != binary_name:
                raise ValueError("Archive Gitleaks inattendue")
            extracted = archive.extractfile(member)
            if extracted is None:
                raise ValueError("Binaire Gitleaks absent de l'archive")
            with extracted, destination.open("wb") as output:
                shutil.copyfileobj(extracted, output)
        destination.chmod(0o755)
    return destination


def scan() -> int:
    target = release_target(platform.system(), platform.machine())
    suffix = ".zip" if target.startswith("windows_") else ".tar.gz"
    archive_name = f"gitleaks_{VERSION}_{target}{suffix}"
    url = f"https://github.com/gitleaks/gitleaks/releases/download/v{VERSION}/{archive_name}"

    with tempfile.TemporaryDirectory(prefix="gitleaks-framework-") as temp_name:
        temp = Path(temp_name)
        archive_path = temp / archive_name
        request = urllib.request.Request(url, headers={"User-Agent": "framework-projets-ia-security-scan"})
        with urllib.request.urlopen(request, timeout=30) as response, archive_path.open("wb") as output:
            shutil.copyfileobj(response, output)

        digest = hashlib.sha256(archive_path.read_bytes()).hexdigest()
        if digest != ASSET_SHA256[target]:
            print("Échec : l'empreinte du scanner téléchargé ne correspond pas.", file=sys.stderr)
            return 2

        binary_name = "gitleaks.exe" if target.startswith("windows_") else "gitleaks"
        binary = extract_binary(archive_path, temp / binary_name, target)
        result = subprocess.run(
            [str(binary), "git", "--redact", "--no-banner", "--log-level", "error", "."],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=300,
            check=False,
        )
        if result.returncode == 0:
            print(f"OK : aucun secret détecté dans l'historique contrôlé (Gitleaks {VERSION}, {target}).")
            return 0
        print(
            "Échec : Gitleaks a détecté un secret ou n'a pas pu terminer l'analyse. "
            "La sortie détaillée est masquée pour éviter d'exposer une valeur ; consulter la documentation de sécurité.",
            file=sys.stderr,
        )
        return result.returncode or 1


if __name__ == "__main__":
    try:
        raise SystemExit(scan())
    except (OSError, ValueError, urllib.error.URLError, subprocess.TimeoutExpired) as error:
        print(f"Échec du contrôle Gitleaks : {type(error).__name__}. Détails masqués.", file=sys.stderr)
        raise SystemExit(2)
