# When Double Rounding is Correct

- Citation key: `saiki2026doublerounding`.
- Authors: Brett Saiki; Bill Zorn; Cynthia Richey; Zachary Tatlock.
- Version/publication: arXiv:2610.09005v2, revised2026-10-15; preprint.
- Source: [primary full text](https://arxiv.org/html/2610.09005v2).
- Reviewed: 2026-12-05. Status: **full-text focused reading**.
- Reading focus: Sections5.1–5.2,6–7 and AppendixA theorem mapping.

## Mechanism and comparison boundary

The authors characterize correct double rounding through abstract number
formats and containment, with Lean4 proofs. Format inference bounds expression
intermediates; MPFX uses suitably wide round-to-odd computations and final
rerounding to implement multiple arithmetic formats.

Correct rerounding and simulator format inference are established mechanisms,
not novel merely because used in an inference engine. The required intermediate
width and exact rounding rules matter. An INT8 continuation carrier is a
narrower fixed-query contract, not arbitrary source recovery or a replacement
for their general results. Library/simulation speedups do not imply target-chip
speed or reduced source-memory traffic.
