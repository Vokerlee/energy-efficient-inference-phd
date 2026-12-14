# Error Analysis of Matrix Multiplication with Narrow Range Floating-Point Arithmetic

- Citation key: `mary2025narrowrange`.
- Theo Mary; Mantas Mikaitis. *SIAM Journal on Scientific Computing*47(4),
  B785–B800,2025; [DOI](https://doi.org/10.1137/24M1685109).
- [Author-hosted preprint](https://perso.lip6.fr/Theo.Mary/doc/NarrowRange.pdf),
  dated24January2025; [accepted-version record](https://eprints.whiterose.ac.uk/id/eprint/224490/).
- Reviewed14December2026: Introduction, Section2 Model1/Table2.1,
  Section3 scaling equations3.1–3.4, Theorem3.1 statement and Section3.2
  discussion. Intermediate full derivations, multiword proofs, code and
  numerical experiments were not independently audited or reproduced.

## Mechanism and transfer

The paper models separate input and accumulation formats, including underflow.
Power-of-two row/column scaling avoids input and accumulation overflow under
its stated magnitude cap. Error bounds distinguish precision loss from range
loss; their relative importance depends on formats, reduction size and scaling.

This is a strong baseline against presenting range/precision separation or
small underflow effects as new principles. Its product-error bounds differ
from an exact per-input format-admission predicate or a minimal streaming
observer. Those claims require their own explicit derivation and comparison.

The paper's hardware examples are dated model instances. Do not assign their
rounding behavior to an unspecified accelerator, replace a source-error budget
with an output-quality guarantee, or infer current device energy from a bound.
