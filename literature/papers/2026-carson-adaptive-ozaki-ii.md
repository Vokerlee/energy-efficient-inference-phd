# Adaptive accuracy-driven parameter selection for the Ozaki-II scheme and its application to block LU factorization

- Citation key: `carson2026adaptiveozaki2`.
- Authors: Erin Carson; Yuxin Ma.
- Version: arXiv2612.11504v1, 7 December 2026; preprint.
- Source: [primary text](https://arxiv.org/html/2612.11504v1).
- Reading: focused Sections 2.2, 3.1–3.3 and the statement/conditions of Section 3.4 Lemma 1, 2026-12-11; unreproduced.

## Mechanism and comparison

Accuracy and CRT reconstruction constraints jointly select asymmetric operand bit counts and the number of modular integer GEMMs. Row/column reductions provide a no-auxiliary-GEMM strategy; sharper alternatives explicitly pay for another product. Output conversion receives its own error allowance.

Section 3.4 bounds the scalar-versus-componentwise optimization gap under interior-bit-count and modulus assumptions. This is close prior for quantitatively trading observer cost against conservatism; generic accuracy-driven selection and cheap norm-based integer-MatMul control are established.

The normwise reference scales error by products of operand norms; it is not relative to the possibly cancelled output. CRT reconstruction, exact integer products, scaling and overflow assumptions must hold. Adaptive block-LU stability is not automatically a neural-network quality bound, and several integer GEMMs may be uneconomic against native BF16/FP8. Its existence neither closes hardware-specific variants nor establishes their benefit. No GPU runtime is treated as target-chip timing or energy.

## Completed-work statistics and rounding direction

Focused refresh, 2026-12-11: Section 4.1, Equations 54–58, Algorithm 2 and
Theorem 1's conditions/reference-rounding argument. Factor-prefix norms update
from newly computed panels without rereading earlier entries. Thus using
completed computation to inform later accuracy is already established.

These are LU-factor prefixes, not completed output channels of one candidate
neural GEMM. The theorem explicitly accounts for rounded norms and reference
construction. Its arithmetic allowance does not turn an ordinary positive
FP32 accumulation into a conservative lower-bound witness for another selector.

## Reference-scale clarification, 2026-12-12

Primary refresh: Section3.1.1, Equations21–29. Both reference choices bound
the magnitude of the real product: row/column norm products or the entrywise
nonnegative product `|A||B|`. Cancellation can make `|AB|` much smaller than
either reference. Thus componentwise accuracy here does not mean relative
accuracy against each possibly cancelled output entry. A candidate-norm gate
against emitted receiving results has a different contract, not automatically
a new estimator. The assumed final correctly rounded CRT conversion also
does not cover arbitrary ordered FP32 tile merges in another implementation.
