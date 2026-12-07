"""Install bundled Codex skills without replacing an existing installation."""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import tempfile


def inventory(directory):
    files = {}
    for item in sorted(directory.rglob("*")):
        relative = item.relative_to(directory)
        if "__pycache__" in relative.parts or item.suffix == ".pyc":
            continue
        if item.is_symlink():
            raise ValueError(f"Unexpected symlink: {relative}")
        if item.is_file():
            files[relative] = hashlib.sha256(item.read_bytes()).hexdigest()
    return files


def install(source, target):
    if target.is_relative_to(source):
        raise ValueError("Choose a destination outside the source skills directory.")
    packages = sorted(p for p in source.iterdir() if p.is_dir())
    if not packages or not all((p / "SKILL.md").is_file() for p in packages):
        raise ValueError("Expected one SKILL.md per skill directory")
    target.mkdir(parents=True, exist_ok=True)
    pending = []
    for package in packages:
        destination = target / package.name
        if destination.is_symlink() or destination.exists():
            if not destination.is_dir() or inventory(package) != inventory(destination):
                raise ValueError(f"Existing skill differs: {destination}. Select another --dest.")
            print(f"Already installed: {package.name}")
        else:
            pending.append(package)
    for package in pending:
        with tempfile.TemporaryDirectory(dir=target, prefix=".xiaofu-") as tmp:
            stage = Path(tmp) / package.name
            shutil.copytree(package, stage)
            if inventory(stage) != inventory(package):
                raise ValueError(f"Copy verification failed: {package.name}")
            stage.rename(target / package.name)
        print(f"Installed: {package.name}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", type=Path, default=Path(os.environ.get("XIAOFU_SKILLS_ROOT") or Path.home() / ".agents" / "skills"))
    args = parser.parse_args()
    try:
        install(Path(__file__).resolve().parents[1] / "skills", args.dest.expanduser().resolve())
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
