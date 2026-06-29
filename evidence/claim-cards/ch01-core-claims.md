---
claim_id: ch01-core-claims
chapter: ch01
status: prototype
claims:
  - claim_id: ch01-claim-001
    claim_text: "AIVC is best introduced as a model-system goal for representing, predicting, simulating, and iteratively correcting cellular behavior, not as a completed product."
    section: "2"
    source_ids: ["ch01-src-001", "ch01-src-002"]
    evidence_grade: A
    is_core_claim: true
    risk_level: medium
    overclaim_risk: "Could imply maturity if wording is too strong."
    needs_revision: false
  - claim_id: ch01-claim-002
    claim_text: "Single-cell foundation models such as Geneformer and scGPT are relevant components but are not equivalent to complete AIVC."
    section: "3.3"
    source_ids: ["ch01-src-001", "ch01-src-003", "ch01-src-004"]
    evidence_grade: A
    is_core_claim: true
    risk_level: medium
    overclaim_risk: "Could overgeneralize model capability."
    needs_revision: false
  - claim_id: ch01-claim-003
    claim_text: "Perturbation prediction must be evaluated with explicit task, data, split, metric, baseline, and limitations."
    section: "8"
    source_ids: ["ch01-src-005", "ch01-src-007"]
    evidence_grade: A
    is_core_claim: true
    risk_level: high
    overclaim_risk: "Benchmark scores may be mistaken for biological understanding."
    needs_revision: false
---

# Chapter 1 Core Claims

These claims are allowed in prototype prose because they have source markers and boundary language.
