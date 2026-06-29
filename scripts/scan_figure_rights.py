from __future__ import annotations

import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FIGURE_DIR = ROOT / "evidence" / "figure-cards"


def main() -> int:
    cards = sorted(FIGURE_DIR.glob("*.md"))
    errors: list[str] = []
    if not cards:
        errors.append(f"no figure cards found in {FIGURE_DIR}")
    for card in cards:
        text = card.read_text(encoding="utf-8")
        if "must_not_copy_original:" not in text:
            errors.append(f"{card.relative_to(ROOT)} missing must_not_copy_original")
        if "copyright_status:" not in text:
            errors.append(f"{card.relative_to(ROOT)} missing copyright_status")
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print(f"OK: {len(cards)} figure card(s) include rights fields")
    return 0


if __name__ == "__main__":
    sys.exit(main())
