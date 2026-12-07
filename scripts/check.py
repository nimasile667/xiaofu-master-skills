"""Verify the release file list, bundled entries and offline core smoke test."""
import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys


def verify(root):
    manifest = root / "CHECKSUMS.sha256"
    expected = {}
    for line in manifest.read_text(encoding="utf-8").splitlines():
        digest, rel = line.split("  ", 1)
        if rel in expected or len(digest) != 64:
            raise ValueError("Malformed or duplicate checksum entry")
        expected[rel] = digest
    for rel, digest in expected.items():
        path = (root / rel).resolve()
        if not path.is_relative_to(root) or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Invalid file: {rel}")
    files = [root / rel for rel in expected]
    for path in files:
        if path.suffix == ".py":
            ast.parse(path.read_text(encoding="utf-8-sig"), filename=str(path))
        if path.suffix == ".json":
            json.loads(path.read_text(encoding="utf-8-sig"))
    packages = sorted((root / "skills").iterdir())
    for package in packages:
        if package.is_dir() and not (package / "SKILL.md").is_file():
            raise ValueError(f"Missing entry: {package.name}")
    print(f"Verified {len(files)} checksums and {sum(p.name == 'SKILL.md' for p in files)} skill entries.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--files-only", action="store_true")
    opts = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    verify(root)
    if not opts.files_only:
        validator = root / "skills" / "shortvideo-growth-agent" / "scripts" / "validate_installation.py"
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1")
        subprocess.run([sys.executable, "-B", "-X", "utf8", str(validator)], check=True, env=env)
