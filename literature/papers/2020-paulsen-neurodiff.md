# NeuroDiff: Scalable Differential Verification of Neural Networks using Fine-Grained Approximation

- Citation key: `paulsen2020neurodiff`.
- Authors: Brandon Paulsen; Jingbo Wang; Jiawei Wang; Chao Wang.
- Publication/version: ASE 2020; DOI 10.1145/3324884.3416560.
- Source: [primary text](https://chaowang-vt.github.io/pubDOC/PaulsenWWW20_ASE_NeuroDiff.pdf).
- Reviewed: 2026-12-09. Focused primary reading: Sections 2.2–2.3, 3.1 and selected Section 4.3 bounds; all symbolic allocation rules and artifact not audited.

## Mechanism and comparison boundary

Strengthens differential verification with convex bounds on paired ReLU
differences and selected symbolic variables for hidden neurons with accumulated
approximation error. Independent network bounds can lose correlations; earlier
ReluDiff can still lose precision at unstable activations.

Preserving cross-execution dependencies and selectively retaining symbolic
state are existing techniques. The inspected network model maps real-valued
inputs through affine and ReLU operations. Do not infer bit-accurate custom
matrix arithmetic, arbitrary quantizer decisions or simulator speedup from its
verification results. These remain separate transfer obligations, not automatic
novelty. No implementation or reported speedup was reproduced.
