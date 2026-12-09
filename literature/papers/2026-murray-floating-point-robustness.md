# Lipschitz-Based Robustness Certification Under Floating-Point Execution

- Citation key: `murray2026fprobustness`.
- Author: Toby Murray.
- Version: arXiv:2603.13334v7, 7 November 2026; first submitted 6 March 2026.
- Sources: [version record](https://arxiv.org/abs/2603.13334v7); [primary text](https://arxiv.org/html/2603.13334v7).
- Reviewed: 2026-12-09; focused primary Sections 3.1–3.2 and 5–7, especially Lemma 6.1/Theorem 6.2. Mechanisation and experiments not reproduced.

## Mechanism and assumptions

Separates real-network sensitivity from finite-execution deviation rather
than treating floating-point execution as Lipschitz. The certificate accounts
for rounding at both compared executions and sufficient overflow conditions.
Pre-deployment high-precision measurements can tighten propagated radii.

The main theory assumes pointwise, zero-preserving, Lipschitz and floating-point
exact activations; ReLU and identity qualify, while ordinary sigmoid/tanh
implementations are excluded. The stated floating-point model uses RNE and
gradual underflow; the FTZ extension is distinguished from the mechanised
result. Do not silently transfer it to arbitrary matrix-core arithmetic.

## Relevance and comparison scope

Provides a strong comparator for separating algebraic and finite-reference
errors and for accounting for the certifier's own arithmetic. Classification
robustness over an input ball differs from preserving internal quantizer codes,
scale decisions and complete live state during a simulator execution.

The inspected theorem does not instantiate the latter protocol; that narrower
boundary neither invalidates the theorem nor establishes a new contribution.
Reported CPU costs and certification rates remain author measurements.
