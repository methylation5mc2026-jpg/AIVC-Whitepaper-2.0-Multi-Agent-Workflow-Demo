from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CHAPTER = ROOT / "book" / "chapters-v0" / "01-what-is-aivc.md"
MIN_SOURCE_MARKERS = 5


def main() -> int:
    if not CHAPTER.exists():
        print(f"ERROR: missing chapter: {CHAPTER}")
        return 1
    text = CHAPTER.read_text(encoding="utf-8")
    errors: list[str] = []
    if "[NEEDS_SOURCE]" in text:
        errors.append("chapter contains [NEEDS_SOURCE]")
    markers = re.findall(r"\[S:[^\]]+\]", text)
    if len(markers) < MIN_SOURCE_MARKERS:
        errors.append(f"chapter has too few source markers: {len(markers)} < {MIN_SOURCE_MARKERS}")
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print(f"OK: chapter has {len(markers)} source markers and no [NEEDS_SOURCE]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
