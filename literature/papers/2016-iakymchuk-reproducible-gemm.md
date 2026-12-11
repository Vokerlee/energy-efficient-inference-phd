# Reproducible and Accurate Matrix Multiplication

- Citation key: `iakymchuk2016reproduciblegemm`.
- Authors: Roman Iakymchuk; David Defour; Caroline Collange; Stef Graillat (current publisher metadata; the archived chapter title page uses Sylvain Collange).
- Publication: LNCS9553, pp.126–137, 2016; [publisher record](https://link.springer.com/chapter/10.1007/978-3-319-31769-4_11), DOI10.1007/978-3-319-31769-4_11.
- Text: [archived chapter mirror](https://scispace.com/pdf/reproducible-and-accurate-matrix-multiplication-38zjsfabyf.pdf), following two repository/cover pages.
- Reviewed: 2026-12-11. Full-text focused reading of Sections 2, 3.1 and 4.1, with Section 4.2's baseline discussion. No implementation or performance reproduction.

## Mechanism

ExGEMM combines error-free product transformations, register-resident floating
expansions, long accumulators and final rounding. A residual that survives the
expansion is transferred to a long accumulator. Zero-residual early exit
already makes filtering depend on input values and branch behavior.

The final expansion is flushed to a long accumulator even when intermediate
filtering sufficed. Expansion size, register pressure and accumulator storage
matter. The evaluated baseline is the authors' tuned nondeterministic GEMM;
its performance must not be presented as a cuBLAS speed comparison.

## Relevance and limits

Adaptive exact filtering and a more expensive residual path are established
prior art. Compare their actual operations and reference target before
claiming a new adaptive simulator.

Correct rounding of the exact real product differs from matching every ordered
rounding boundary of a specified device. Conversely, specifying a different
reference alone does not establish a useful new algorithm. A pre-execution
equivalence condition must account for its observation cost and exceptional
values. No neural coverage, target-chip energy result or modern-GPU speedup
is inferred from this historical implementation.
