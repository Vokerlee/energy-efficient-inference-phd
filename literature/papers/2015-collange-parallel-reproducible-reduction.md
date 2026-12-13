# Numerical reproducibility for the parallel reduction on multi- and many-core architectures

- Citation key: `collange2015reproreduction`.
- Authors: Caroline Collange; David Defour; Stef Graillat; Roman Iakymchuk (current publisher metadata; archived PDF uses S. Collange).
- Publication: Parallel Computing49,83–97,2015; DOI10.1016/j.parco.2015.09.001.
- Source: [author PDF](https://perso.lip6.fr/Stef.Graillat/papers/parco2015.pdf).
- Reviewed: 2026-12-13. Focused Sections2.1–2.2,3.1–3.2 and4.3.2; Algorithms1,3,4 and the bandwidth-limit discussion. Proofs, code and benchmarks not reproduced.

## Mechanism and comparison

Error-free transformations retain residuals in register expansions; a nonzero remaining residual enters a long fixed-point accumulator. Early exit depends on data and branch handling. Carry-save digits reduce normalization frequency, while reduction of partial accumulators increases payload.

This is prior for adaptive exact filtering, multiword retention and residual fallback. Preserving an exact sum differs from preserving enough information to change its coefficients later. An early one-word conversion can still erase information needed by a later cancellation.

## Limits

The paper's favorable large-reduction performance uses available arithmetic behind bandwidth limits. It is not evidence that the extra operations are free for compute-bound tensor inference. Expansion length, carried digits, metadata, merging and final rounding remain paid. [The later ExGEMM chapter](2016-iakymchuk-reproducible-gemm.md) supplies the matrix extension.
