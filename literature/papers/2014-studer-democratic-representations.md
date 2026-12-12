# Democratic Representations

- Citation key: `studer2014democratic`.
- Authors: Christoph Studer; Tom Goldstein; Wotao Yin; Richard G. Baraniuk.
- Version: author manuscript dated14January2014; arXiv:1401.3420.
- Source: [primary text](https://www.csl.cornell.edu/~studer/papers/14TIT-linf-submitted.pdf).
- Reviewed: 2026-12-12. **Focused primary reading**: Abstract, SectionI opening optimization and SectionI.A.1 vector-quantization application. Later uncertainty-principle bounds and solvers not audited.

## Mechanism and comparison boundary

Minimizes the maximum coefficient magnitude while retaining consistency
with an underdetermined linear synthesis operator, optionally allowing a
bounded reconstruction residual. This spreads the represented signal across
coefficients and connects dynamic-range reduction to scalar quantization.

The general strategy of choosing a lower-range representative of the same
linear output is therefore established prior. An exact receiver-kernel shift
is a restricted instance of this representation problem, not a new general
quantization principle.

The focused text does not price a fixed neural receiver, causal activation
stream, finite direction bank or systolic coefficient delivery. Those are
implementation and comparison obligations, not automatic novelty from a new
application. Generic frame guarantees cannot be assumed for arbitrary learned
or quantized weight matrices.
