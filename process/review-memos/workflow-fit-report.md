# Workflow Fit Report: AIVC Scientific Writing

Status: prototype finding.

## 1. Which Parts Fit AIVC Scientific Writing?

The 13-agent apparatus fits AIVC writing where the work is pipeline-shaped rather than inspiration-shaped. The most useful pieces are:

- Role separation: research, prose, fact-check, red-team, reader review, copyright, and publishing strategy should not be collapsed into one voice.
- Source ledger before prose: this is essential for AIVC because plausible-sounding biological claims can be wrong, overbroad, or unsupported.
- Review gates: science audit, benchmark audit, copyright audit, and reader audit catch different failure modes.
- Publishing pipeline: useful only after scientific and copyright gates pass.

## 2. Which Parts Do Not Fit Or Need Reinforcement?

The original book-workflow style is not enough for technical scientific writing if it treats sources mainly as rhetorical support. AIVC writing needs stronger source-to-claim binding, versioned dataset records, benchmark split records, and explicit uncertainty labels.

The biggest mismatch is that scientific writing cannot rely on a persuasive narrative arc alone. A strong chapter still fails if it blurs benchmark accuracy, biological mechanism, causality, or clinical relevance.

## 3. New Gates Needed For Science Compared With Political/Social Writing

Scientific AIVC writing needs additional gates:

- Source metadata gate: DOI/URL, status, evidence grade, and source limitations.
- Dataset/version gate: dataset version, preprocessing, license, organism, cell context, and modality.
- Methods gate: task, input, output, baseline, metric, split, and leakage risk.
- Causality gate: correlation, perturbation, intervention, and mechanism must be distinguished.
- Reproducibility gate: claims about runs or benchmarks need commands, configs, and artifacts.
- Biosafety gate: avoid actionable wet-lab or harmful engineering instructions.

## 4. Additional Roles Needed?

Yes.

- Methods auditor: needed for model and analysis design.
- Benchmark auditor: needed because benchmark claims are easy to overread.
- Dataset auditor: needed for versioning, licensing, sample bias, and metadata.
- Reproducibility auditor: needed when the book later reports experiments or code runs.
- Figure/copyright auditor: already represented by Nancy and should remain mandatory.
- Biological safety auditor: should be split out from Nancy if later chapters discuss experimental design or perturbation engineering in more detail.

## 5. Problems Exposed By Chapter 1 Prototype

- A short chapter can cite core sources, but deeper modality sections need more primary sources before they become final.
- The current source ledger mixes verified sources with one benchmark seed marked `needs_verification`; scripts can catch status but cannot judge scientific sufficiency.
- The reader-facing chapter needs more concrete examples of leakage, OOD transfer, and failed perturbation transfer.
- The workflow needs claim-card coverage for every strong paragraph, not only core claims.
- Figure cards are useful, but future rendered figures need a separate visual QA and rights checklist.

## 6. Next Workflow Iteration

- Require one claim card per core paragraph before prose freeze.
- Add dataset cards for CELLxGENE Census, Human Cell Atlas, CMap/L1000, JUMP Cell Painting, Perturb-seq, and Open Problems.
- Add benchmark-specific audit templates with split and metric fields.
- Add a reproducibility role before any chapter reports local experiments.
- Add cold-reader examples earlier, not only after the first full draft.
- Keep publishing work downstream of science and rights gates.
