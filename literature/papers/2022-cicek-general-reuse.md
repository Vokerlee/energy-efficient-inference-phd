# General Reuse-Centric CNN Accelerator

- Citation key: `cicek2022generalreuse`.
- Authors: Nihat Mert Cicek; Lin Ning; Ozcan Ozturk; Xipeng Shen.
- Version: IEEE Transactions on Computers71(4):880–891; online9March2021.
- Source: [primary paper](https://yoksis.bilkent.edu.tr/pdf/files/15285.pdf).
- Reviewed: 2026-12-12.

Focused primary reading: Sections3–4,5.1,6–7 and8.1.3. Later performance/energy studies were not reproduced; publication dates come from the primary first page.

## Mechanism and comparison boundary

A hardware discovery engine groups activation subvectors through LSH and computes centroids. Similarity detection, centroid calculation and control form a pipeline; dependencies require stalls or forwarding. An on-the-fly unfolding module supplies convolution windows, and dedicated caching reduces repeated movement. The discovery engine can precede another matrix accelerator. Section8.1.3 selects hash count and vector length per network through hyperparameter optimization; runtime clustering and prepared settings must be distinguished.

Therefore hardware implementation alone does not distinguish generic activation-similarity reuse. A correction policy must demonstrate an additional useful capability under matched preparation, buffering, selection and matrix costs. Online clusters do not by themselves prove output-error bounds or a calibration-free precision policy. The focused reading does not exclude every residual-aware finite-arithmetic policy, nor transfer the reported design to another array's cycle or energy model.
