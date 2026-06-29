from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_claim_card_has_required_fields():
    card = ROOT / "evidence/claim-cards/ch01-core-claims.md"
    text = card.read_text(encoding="utf-8")
    for field in ["claim_id:", "claim_text:", "source_ids:", "evidence_grade:", "risk_level:", "needs_revision:"]:
        assert field in text


def test_claim_card_references_chapter_sources():
    text = (ROOT / "evidence/claim-cards/ch01-core-claims.md").read_text(encoding="utf-8")
    assert "ch01-src-001" in text
    assert "ch01-src-005" in text
