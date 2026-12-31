"""Install selected skills from this checkout without replacing existing files."""
import argparse
import hashlib
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def is_link(path):
    return path.is_symlink() or getattr(path, "is_junction", lambda: False)()


def manifest(folder):
    if is_link(folder):
        raise ValueError(f"Linked skill directory is not supported: {folder}")
    result = {}
    for path in sorted(folder.rglob("*")):
        rel = path.relative_to(folder)
        if "__pycache__" in rel.parts or path.suffix == ".pyc":
            continue
        if is_link(path):
            raise ValueError(f"Linked skill file is not supported: {path}")
        if path.is_file():
            result[rel.as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result


def available(root):
    result = {}
    for folder in sorted(root.iterdir()):
        if not folder.is_dir() or not (folder / "SKILL.md").is_file():
            continue
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", folder.name):
            raise ValueError(f"Invalid skill directory: {folder.name}")
        content = (folder / "SKILL.md").read_text(encoding="utf-8-sig")
        parts = content.split("---", 2)
        if len(parts) != 3 or parts[0] != "" or not re.search(
            rf"(?m)^name:\s*{re.escape(folder.name)}\s*$", parts[1]
        ):
            raise ValueError(f"Missing matching skill name: {folder.name}")
        result[folder.name] = folder
    return result


def install(root, dest, names, dry_run=False):
    skills = available(root)
    names = sorted(set(names or skills))
    if not names:
        raise ValueError("No skills found")
    plan = []
    for name in names:
        if name not in skills:
            raise ValueError(f"Unknown skill: {name}")
        source = skills[name]
        target = dest / name
        source_files = manifest(source)
        if is_link(target):
            raise ValueError(f"Refusing linked destination: {target}")
        if target.exists():
            if not target.is_dir() or source_files != manifest(target):
                raise ValueError(f"Refusing to replace customized or older skill: {target}")
            plan.append(("unchanged", source, target))
        else:
            plan.append(("install", source, target))
    for action, source, target in plan:
        print(f"{action}: {target}")
        if dry_run or action == "unchanged":
            continue
        dest.mkdir(parents=True, exist_ok=True)
        shutil.copytree(source, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        if manifest(source) != manifest(target):
            raise ValueError(f"Verification failed: {target}")
    return plan


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--client", choices=("codex", "claude"), required=True)
    parser.add_argument("--skill", action="append", help="Repeat to install specific skills (default: all).")
    parser.add_argument("--dest", type=Path, help="Optional custom skills directory.")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    dest = args.dest or Path.home() / f".{args.client}" / "skills"
    try:
        install(ROOT, dest, args.skill, args.dry_run)
    except (ValueError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
