# 03 Benchmark and Evaluation Discipline

Benchmarks are measurement instruments, not automatic truth.

Rules:

- A benchmark claim must name task, dataset, split, metric, baseline, and limitation.
- Accuracy is not biological mechanism understanding.
- In-distribution performance does not imply out-of-distribution transfer.
- Cell type transfer, perturbation transfer, dose transfer, time transfer, and combination perturbation are separate evaluation questions.
- Leakage risk must be mentioned whenever training and test distributions may overlap through donors, batches, genes, cell lines, perturbations, or preprocessing choices.
- Benchmark gaming is a standing risk in public leaderboards.
