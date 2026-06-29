import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_source_ledger_script_passes():
    result = subprocess.run(
        [sys.executable, "scripts/validate_source_ledger.py"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_source_ledger_has_minimum_seed_count():
    text = (ROOT / "evidence/source-ledger/chapter-sidecars/ch01.yml").read_text(encoding="utf-8")
    assert text.count("source_id: ch01-src-") >= 8
