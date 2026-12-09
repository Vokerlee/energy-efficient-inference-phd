# ReluDiff: Differential Verification of Deep Neural Networks

- Citation key: `paulsen2020reludiff`.
- Authors: Brandon Paulsen; Jingbo Wang; Chao Wang.
- Publication/version: ICSE 2020; DOI 10.1145/3377811.3380337.
- Source: [primary text](https://chaowang-vt.github.io/pubDOC/PaulsenWW20_ICSE_ReluDiff.pdf).
- Reviewed: 2026-12-09. Focused primary reading: Sections 3.2–4 and the implementation paragraph in Section 6; backward refinement proofs and artifact not audited.

## Mechanism and comparison boundary

Propagates differences between corresponding neurons of two related
ReLU networks, retaining input dependencies instead of subtracting independently
computed output intervals. Affine differences and activation cases have separate
transformers. Refinement splits the input region using differential sensitivity.
The implementation explicitly uses outward rounding.

Relational analysis and cancellation of shared uncertainty are established
mechanisms. The inspected problem bounds output differences over an input
region; it does not establish cheap exact replay of arbitrary accelerator
accumulation or a certificate for ranking two candidate losses against one
unknown finite-arithmetic reference. This comparison boundary is not a novelty
proof. No verifier or published performance result was reproduced.
