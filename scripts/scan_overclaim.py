from __future__ import annotations

import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CHAPTER_DIR = ROOT / "book" / "chapters-v0"
HIGH_RISK_TERMS = [
    "革命性",
    "颠覆",
    "终局",
    "完全解决",
    "证明了",
    "必然",
    "unprecedented",
    "revolutionary",
    "solve biology",
]


def scan(path: Path) -> list[str]:
    warnings: list[str] = []
    text = path.read_text(encoding="utf-8")
    lower = text.lower()
    for term in HIGH_RISK_TERMS:
        haystack = lower if term.isascii() else text
        needle = term.lower() if term.isascii() else term
        if needle in haystack:
            warnings.append(f"{path.relative_to(ROOT)} contains high-risk term: {term}")
    return warnings


def main() -> int:
    warnings: list[str] = []
    for path in sorted(CHAPTER_DIR.glob("*.md")):
        warnings.extend(scan(path))
    if warnings:
        for warning in warnings:
            print(f"WARNING: {warning}")
    else:
        print("OK: no overclaim terms found in chapter drafts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
