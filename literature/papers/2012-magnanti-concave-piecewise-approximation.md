# Separable Concave Optimization Approximately Equals Piecewise-Linear Optimization

- Citation key: `magnanti2012concaveapproximation`.
- Authors: Thomas L. Magnanti; Dan Stratila.
- Version: [arXiv1201.3148v1](https://arxiv.org/abs/1201.3148v1), submitted 16 January 2012; manuscript dated 13 January.
- Source: [primary manuscript](https://arxiv.org/pdf/1201.3148v1).
- Reviewed: 2026-12-11. Full-text focused reading of Section 2's construction/Lemma 1 and Section 2.1's tangent reduction and lower-bound statement. Remaining proofs, applications and experiments were not audited or reproduced. Earlier conference and later versions were not compared.

## Mechanism

Nonnegative concave functions are approximated from above by a lower envelope
of tangent lines. Geometrically spaced support points provide a multiplicative
approximation under explicit domain and monotonicity assumptions; right
derivatives handle nondifferentiable points. The paper also studies necessary
piece counts, including a square-root-function example.

## Relevance and limits

Geometric tangent tables and multiplicative metadata-compression arguments
are established mathematics, not new quantization principles. This is a
foundation for checking prepared support-envelope approximations.

A lower bound for a particular smooth function is not automatically a lower
bound for every matrix's finite ranked support curve. Restricting the available
tangents, forcing endpoints or rounding stored coefficients changes the
optimization class. Runtime statistics, finite enclosures, conditional error
laws and neural quality require separate evidence. A smaller table does not
recover positional information absent from the observer, nor establish a
profitable hardware controller. No implementation was run.
