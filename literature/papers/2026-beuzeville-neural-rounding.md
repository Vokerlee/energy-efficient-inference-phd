# Deterministic and probabilistic rounding error analysis of neural networks in floating-point arithmetic

- Citation key: `beuzeville2026neuralrounding`.
- Authors: Théo Beuzeville; Alfredo Buttari; Serge Gratton; Theo Mary.
- Publication: IMA Journal of Numerical Analysis,draf130,22February2026; DOI10.1093/imanum/draf130.
- Sources: [publisher metadata](https://academic.oup.com/imajna/advance-article-abstract/doi/10.1093/imanum/draf130/8494503); [reviewed author manuscript](https://perso.lip6.fr/Theo.Mary/doc/BEA_NN.pdf).
- Reviewed: 2026-12-11. **Focused primary reading** of the manuscript revised20May2025: Section2.6 and Sections4.1–4.4. The journal revision received15October2025 is not compared; published full text unavailable. Results unreproduced.

## Mechanism and assumptions

Derives deterministic and probabilistic forward/backward rounding bounds for
multilayer floating-point networks. Conditional centering and bounded errors
support martingale-based matrix-arithmetic estimates. Sections4.1–4.2 distinguish
deterministically bounded activation error from a stronger centered activation
model, whose applicability depends on the implementation.

Generic probabilistic neural-error propagation is established. The optional
random-parameter assumptions are separate from assumptions on numerical noise.

## Relevance and limits

Useful closest prior for connecting numerical arithmetic, nonlinear layers
and whole-network guarantees. Measured cancellation or approximate zero means
do not establish the stipulated conditional law. Preserve reference arithmetic,
underflow/overflow conditions and activation-implementation assumptions.

The inspected statements do not instantiate our finite-random-bit activation
controller or price its metadata and online decisions. That boundary alone
does not establish novelty. Do not attribute manuscript theorem details to
the later journal revision without comparing it.
