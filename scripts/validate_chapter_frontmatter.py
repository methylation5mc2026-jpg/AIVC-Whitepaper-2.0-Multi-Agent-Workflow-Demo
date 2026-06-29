from __future__ import annotations

import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CHAPTER_DIR = ROOT / "book" / "chapters-v0"
REQUIRED = {"chapter_id", "title", "status", "source_sidecar"}


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        return {}
    fields: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" not in line or line.startswith(" "):
            continue
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip().strip('"')
    return fields


def validate_file(path: Path) -> list[str]:
    fields = parse_frontmatter(path.read_text(encoding="utf-8"))
    errors: list[str] = []
    if not fields:
        return [f"{path.relative_to(ROOT)} missing YAML frontmatter"]
    missing = REQUIRED - fields.keys()
    if missing:
        errors.append(f"{path.relative_to(ROOT)} missing fields: {', '.join(sorted(missing))}")
    sidecar = fields.get("source_sidecar")
    if sidecar and not (ROOT / sidecar).exists():
        errors.append(f"{path.relative_to(ROOT)} source_sidecar does not exist: {sidecar}")
    return errors


def main() -> int:
    errors: list[str] = []
    chapters = sorted(CHAPTER_DIR.glob("*.md"))
    if not chapters:
        errors.append("no chapter files found")
    for chapter in chapters:
        errors.extend(validate_file(chapter))
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print(f"OK: {len(chapters)} chapter frontmatter block(s) valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
