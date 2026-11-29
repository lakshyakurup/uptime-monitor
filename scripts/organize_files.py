#!/usr/bin/env python3
import argparse
import shutil
from pathlib import Path

EXT_MAP = {
    ".txt": "text",
    ".md": "text",
    ".csv": "data",
    ".json": "data",
    ".py": "code",
    ".js": "code",
    ".html": "web",
    ".css": "web",
    ".png": "images",
    ".jpg": "images",
    ".jpeg": "images",
    ".svg": "images",
}

def unique_dest(dest: Path) -> Path:
    if not dest.exists():
        return dest
    stem, suffix = dest.stem, dest.suffix
    i = 1
    while True:
        candidate = dest.with_name(f"{stem}_{i}{suffix}")
        if not candidate.exists():
            return candidate
        i += 1

def main():
    p = argparse.ArgumentParser(description="Organize files by type")
    p.add_argument("source", help="Source directory")
    p.add_argument("--destination", default=None, help="Destination root")
    p.add_argument("--dry-run", action="store_true", help="Preview only")
    args = p.parse_args()

    src = Path(args.source)
    if not src.is_dir():
        raise SystemExit(f"Source not found: {src}")

    dest_root = Path(args.destination) if args.destination else src / "organized"

    for f in src.rglob("*"):
        if not f.is_file():
            continue
        category = EXT_MAP.get(f.suffix.lower(), "other")
        target_dir = dest_root / category
        target = unique_dest(target_dir / f.name)

        if args.dry_run:
            print(f"[DRY-RUN] {f} → {target}")
        else:
            target_dir.mkdir(parents=True, exist_ok=True)
            shutil.move(str(f), str(target))
            print(f"Moved {f.name} → {target}")

if __name__ == "__main__":
    main()
