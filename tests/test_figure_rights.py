import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_figure_rights_script_passes():
    result = subprocess.run(
        [sys.executable, "scripts/scan_figure_rights.py"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_figure_cards_do_not_reference_copied_images():
    for card in (ROOT / "evidence/figure-cards").glob("*.md"):
        text = card.read_text(encoding="utf-8")
        assert "must_not_copy_original: true" in text
        assert "original schematic spec" in text
