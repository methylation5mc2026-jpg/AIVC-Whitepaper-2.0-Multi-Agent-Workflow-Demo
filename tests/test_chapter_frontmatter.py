import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_chapter_frontmatter_script_passes():
    result = subprocess.run(
        [sys.executable, "scripts/validate_chapter_frontmatter.py"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_chapter_has_source_markers():
    text = (ROOT / "book/chapters-v0/01-what-is-aivc.md").read_text(encoding="utf-8")
    assert text.count("[S:ch01-src-") >= 10
