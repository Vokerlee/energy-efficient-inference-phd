# Lessons Learned on the Path to Guaranteeing the Error Bound in Lossy Quantizers

- Alex Fallin and Martin Burtscher; CoDaC workshop, July 2024.
- [Primary paper](https://userweb.cs.txstate.edu/~burtscher/papers/codac24.pdf),
  [author publication record](https://userweb.cs.txstate.edu/~burtscher/publications.html).
- Reviewed 2026-12-13: Sections 2–3; Section 6 result tables inspected, not reproduced. Complete code and exhaustive validation not audited.

## Established implementation baseline

The LC quantizers reconstruct candidates, check their errors and retain
violating values losslessly. The paper addresses CPU/GPU differences from
FMA and mathematical functions, special values and an integer absolute-value
corner case. Its reported correctness fixes trade compression ratio against
guaranteed reconstruction error.

## Research boundary

Tentative encoding followed by a direct check and lossless escape is a strong
existing baseline for a proposed runtime observer. Separate observation must
justify its acquisition cost. An ideal dyadic-scale proof does not cover
finite decoder arithmetic, flags or device parity automatically. Reported
compressor throughput establishes no accelerator energy result.
