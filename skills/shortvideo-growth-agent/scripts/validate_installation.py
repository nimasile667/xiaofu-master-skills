"""Validate this copy and optionally inspect the explicitly selected skill catalog."""
import argparse
import os
import re
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "references" / "drama-skills-integration.md"
BUNDLE_DIRS = (
    "creator-buddy/video-Skills",
    "creator-buddy/gzh-Skills",
    "creator-buddy/xhs-Skills",
    "oside-higgsfield/skills",
)
DECLARED_ALIASES = {
    "oside-higgsfield": {"higgsfield"},
    "xhs-hotnotes": {"xiaohongshu-search"},
}


def optional_names():
    """The table is both the human-facing index and the source for detection."""
    names = []
    for line in CATALOG.read_text(encoding="utf-8").splitlines():
        if line.startswith("|"):
            names.extend(re.findall(r"\x60([a-z][a-z0-9-]+)\x60", line))
    return sorted(set(names))


def nested_entries(root):
    entries = {}
    for relative in BUNDLE_DIRS:
        parent = root / relative
        if parent.is_dir():
            for entry in sorted(parent.glob("*/SKILL.md")):
                entries.setdefault(entry.parent.name, []).append(entry)
    return entries


def entry_status(entry, expected):
    try:
        lines = entry.read_text(encoding="utf-8-sig").splitlines()
    except (OSError, UnicodeError):
        return "invalid-entry"
    if not lines or lines[0].strip() != "---":
        return "invalid-entry"
    end = next((index for index in range(1, len(lines)) if lines[index].strip() == "---"), None)
    if end is None:
        return "invalid-entry"
    fields = [line.split(":", 1)[1].strip() for line in lines[1:end] if line.startswith("name:")]
    if len(fields) != 1:
        return "invalid-entry"
    declared = fields[0].split(" #", 1)[0].strip().strip("'\"")
    return "entry-present" if declared in expected else "invalid-entry"


def probe(root, name, nested=None):
    if nested is None:
        nested = nested_entries(root)
    paths = [root / name / "SKILL.md", *nested.get(name, [])]
    expected = {name} | DECLARED_ALIASES.get(name, set())
    for directory, aliases in DECLARED_ALIASES.items():
        if name in aliases:
            paths.append(root / directory / "SKILL.md")
            paths.extend(nested.get(directory, []))
            expected.add(directory)
    states = [entry_status(path, expected) for path in paths if path.exists()]
    if "entry-present" in states:
        return "entry-present"
    return "invalid-entry" if states else "not-installed"


def extension_inventory(catalog):
    nested = nested_entries(catalog)
    names = set(optional_names()) | set(nested)
    if (catalog / "oside-higgsfield" / "SKILL.md").exists():
        names.add("oside-higgsfield")
    return [(name, probe(catalog, name, nested)) for name in sorted(names)]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extensions", action="store_true", help="also report optional local entry points")
    parser.add_argument("--skills-root", type=Path, help="optional skills directory (or XIAOFU_SKILLS_ROOT)")
    args = parser.parse_args(argv)
    if args.skills_root and not args.extensions:
        parser.error("--skills-root requires --extensions")
    result = subprocess.run(
        [sys.executable, "-I", "-S", "-B", "-X", "utf8", "-m", "unittest",
         "discover", "-s", str(ROOT / "tests"), "-p", "test_*.py"],
        cwd=ROOT, check=False,
    )
    if result.returncode:
        return result.returncode
    print("PASS: portable base (standard library; no external skills required).", flush=True)
    if args.extensions:
        catalog = args.skills_root or Path(os.environ.get("XIAOFU_SKILLS_ROOT") or ROOT.parent)
        if not catalog.is_dir():
            parser.error("optional skills directory does not exist")
        for name, status in extension_inventory(catalog):
            print(f"{status:15} {name}")
        print("Only entry files were inspected. Upstream code, accounts and services were not run.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
