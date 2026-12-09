# Accelerated Diffusion Models via Speculative Sampling

- Citation key: `debortoli2025speculativediffusion`.
- Authors: Valentin De Bortoli; Alexandre Galashov; Arthur Gretton; Arnaud Doucet.
- Version: ICML2025, PMLR267:12590–12631; primary author version arXiv2501.05370v2,6July2025.
- Source: [primary text](https://arxiv.org/html/2501.05370v2).
- Reviewed: 2026-12-09. Focused primary reading of Sections3.1–3.3, Algorithms3–4 and Section4.1 cost assumptions. [Publisher record](https://proceedings.mlr.press/v267/de-bortoli25a.html). Complete appendix proofs/artifacts not audited.

## Mechanism and comparison boundary

Uses cheap or frozen-target drafts, batched target evaluation and reflection
maximal coupling of equal-covariance Gaussian transitions. The target law is
preserved in the stated mathematical model, rather than a fixed-seed path.
Algorithm3 evaluates target means at draft states; Algorithm4 uses their actual
mean difference for acceptance and reflection. Target-free verification is not
established by these inspected algorithms.

Section4.1 counts a parallel batch as one target-evaluation cost. That latency
model does not imply fewer target MACs or energy for compute-bound hardware.
Frozen drafts avoid training another network; independent drafts are distinct.
A smaller target/draft difference relative to sampling noise improves acceptance.

Generic distribution-preserving speculative diffusion and Gaussian reflection
are prior art. A bounded approximate-mean observer would need its own sound
information contract, verification cost and finite-arithmetic analysis. Ideal
Gaussian laws are not bitwise equivalence to a finite RNG or hardware simulator.
No reported generation or speed result reproduced.
