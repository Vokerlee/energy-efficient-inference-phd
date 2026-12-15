# SpectralCache: Frequency-Aware Error-Bounded Caching for Accelerating Diffusion Transformers

- Citation key: `li2026spectralcache`.
- Guandong Li. arXiv2603.05315v1, 5 March 2026.
- [Primary text](https://arxiv.org/html/2603.05315v1).
- Focused reading, 15 December 2026: Sections 4.1–4.6, Algorithm 1,
  equations 4–14 and main-text theorem/proof sketches. Referenced supplementary
  proofs were not available in the inspected text; experiments/code not audited.

## Mechanism and comparison boundary

The method combines timestep-adjusted thresholds, a consecutive-cache counter
and two feature-band checks. Its operational split is along feature dimensions,
not the explicit DCT used in its motivating analysis. The counter limits reuse
length; it does not debit a measured absolute numerical-error budget.

Theorem 1 bounds whole-output error after additive residual reuse using a
block Lipschitz constant. A bound for the full map does not automatically
bound the residual map obtained by subtracting the input; that bridge needs
additional justification. Do not treat the displayed assumptions alone as a
verified native or full-trajectory guarantee. The correlation-based
false-positive theorem also needs its missing probabilistic premises/proof.

This is direct prior for combining temporal thresholds and reuse limits.
Device memory costs, numerical certificate acquisition and target energy
remain separate obligations.
