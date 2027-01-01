"""Copy selected Maré skills into one project. No network, global settings or overwrites."""

import argparse
import shutil
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "skills"
DESTINATIONS = {"codex": ".agents", "claude": ".claude"}


def install(root, agent, names, preview=False):
    project = Path(root).resolve(strict=True)
    if not project.is_dir():
        raise ValueError("Select an existing project directory")
    available = {p.name: p for p in SOURCE.iterdir() if (p / "SKILL.md").is_file()}
    unknown = set(names) - available.keys()
    if unknown:
        raise ValueError(f"Unknown skill: {sorted(unknown)}")
    jobs = []
    for name in sorted(set(names) or available):
        src = available[name]
        if src.is_symlink() or any(p.is_symlink() for p in src.rglob("*")):
            raise ValueError(f"Refusing linked files in {src}")
        for target, folder in DESTINATIONS.items():
            if agent not in (target, "both"):
                continue
            parent = project / folder / "skills"
            if any(p.is_symlink() or p.resolve() != p for p in (parent.parent, parent)):
                raise ValueError(f"Refusing a linked destination: {parent}")
            dst = parent / name
            if dst.exists() or dst.is_symlink():
                raise FileExistsError(
                    f"Already exists: {dst}. Review it before updating."
                )
            jobs.append((src, dst))
    for src, dst in jobs:
        if not preview:
            shutil.copytree(
                src, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc")
            )
    return [d for _, d in jobs]


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--project", type=Path, required=True)
    cli.add_argument("--agent", choices=[*DESTINATIONS, "both"], required=True)
    cli.add_argument("--dry-run", action="store_true")
    cli.add_argument(
        "skills", nargs="*", help="Directory names. Omit for the whole kit."
    )
    opts = cli.parse_args()
    try:
        for d in install(opts.project, opts.agent, opts.skills, opts.dry_run):
            print("Would copy" if opts.dry_run else "Installed", d)
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        sys.exit(1)
