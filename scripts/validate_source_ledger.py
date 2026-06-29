from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "evidence" / "source-ledger" / "chapter-sidecars" / "ch01.yml"
REQUIRED = {"source_id", "title", "evidence_grade", "status"}
GRADES = {"A", "B", "C", "D"}
STATUSES = {"verified", "needs_verification"}


def parse_sources(text: str) -> list[dict[str, str]]:
    sources: list[dict[str, str]] = []
    current: dict[str, str] | None = None
    for line in text.splitlines():
        start = re.match(r"^\s*-\s+source_id:\s*(.+?)\s*$", line)
        if start:
            if current:
                sources.append(current)
            current = {"source_id": start.group(1).strip().strip('"')}
            continue
        if current is None:
            continue
        item = re.match(r"^\s{4}([A-Za-z_]+):\s*(.*?)\s*$", line)
        if item:
            key, value = item.groups()
            current[key] = value.strip().strip('"')
    if current:
        sources.append(current)
    return sources


def validate(path: Path = LEDGER) -> list[str]:
    if not path.exists():
        return [f"missing ledger: {path}"]
    sources = parse_sources(path.read_text(encoding="utf-8"))
    errors: list[str] = []
    if not sources:
        errors.append("no sources found")
    for index, source in enumerate(sources, 1):
        missing = REQUIRED - source.keys()
        if missing:
            errors.append(f"source #{index} missing fields: {', '.join(sorted(missing))}")
        grade = source.get("evidence_grade")
        if grade and grade not in GRADES:
            errors.append(f"{source.get('source_id', f'source #{index}')} invalid evidence_grade: {grade}")
        status = source.get("status")
        if status and status not in STATUSES:
            errors.append(f"{source.get('source_id', f'source #{index}')} invalid status: {status}")
    return errors


def main() -> int:
    errors = validate()
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print(f"OK: source ledger valid ({LEDGER})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
