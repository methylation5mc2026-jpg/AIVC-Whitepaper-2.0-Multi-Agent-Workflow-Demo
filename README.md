# AIVC Whitepaper 2.0 Multi-Agent Workflow Demo

This repository is an experimental workflow demo for AIVC Whitepaper 2.0. It tests whether a multi-agent book-writing workflow can support rigorous Chinese scientific writing about AI Virtual Cell / AI for Biology.

Current scope: validate the Chapter 1 workflow prototype. This is not a finished book.

## What This Repository Tests

- Source ledger before prose.
- Scientific fact-check.
- Benchmark audit.
- Copyright and figure audit.
- Cold-reader audit.
- Publishing pipeline prototype.

## Method Boundary

The workflow borrows general engineering ideas from open book-production apparatuses: agent roles, rules, source ledger, review gates, and publishing pipeline. The scientific content, judgments, chapter text, source cards, and audit language here are original to this repository.

## Status

Prototype / experimental.

Do not treat this repository as a formal scientific review, medical advice, investment advice, clinical guidance, or evidence that any AI Virtual Cell system is complete.

## Run Checks

```bash
python3 scripts/validate_source_ledger.py
python3 scripts/scan_overclaim.py
python3 scripts/scan_unsupported_claims.py
python3 scripts/scan_figure_rights.py
python3 scripts/validate_chapter_frontmatter.py
python3 -m pytest tests/ -q
```
