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

## Focus refresh — 2026-12-09

Sections5.1 and6.1–6.2 already justify eliminating a rounding when the inferred
result set fits its target format. A finite-source subtotal lattice and a
predicate-restricted precision bound use that established principle. Their
generic correctness is not a new inference-engine contribution. A separate
question is which candidate arithmetic models remain observationally equivalent
on a specified input predicate; that requires an explicit model family and
distinguishing observations, rather than an unrestricted novelty claim.

## Continuation scope refresh — 13 December 2026

Section5.2's `rnd-RTO-RNE` rule retains precision, quantum and bound premises;
its general carrier supports standard rerounding contracts. The rule does not
claim minimum retained bits for a smaller prescribed continuation menu.
Native multiplication before final quantization needs its own format transfer;
safe rerounding alone does not permit moving that multiplication through a
previous quantizer. Focused rule/AppendixA argument inspected; no Lean rebuild.
