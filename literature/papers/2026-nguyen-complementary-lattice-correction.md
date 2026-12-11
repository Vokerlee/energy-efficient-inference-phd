# Complementary Lattice Correction for Post-Training Quantization

- Citation key: `nguyen2026clc`.
- Authors: Tung Nguyen et al.; full authorship follows the Anthology citation export.
- Publication: Findings of EMNLP2026,3309–3334; DOI10.18653/2026.findings-emnlp.158.
- Sources: [official record](https://aclanthology.org/2026.findings-emnlp.158/); [primary PDF](https://aclanthology.org/2026.findings-emnlp.158.pdf).
- Reviewed: 2026-12-11. **Focused primary reading**: Sections3.1–3.4, Theorem1/Corollary1 and their stated assumptions. Full appendix proofs and experiments not reproduced.

## Mechanism and guarantee

Uses calibration activation means to revise stored weight codes by adjacent
lattice moves. Per-channel selection retains the no-flip option, so aggregate
calibration mean-shift error need not increase; sign alignment alone does
not prevent an individual move from overshooting.

Theorem1 separates mean-shift gain from a covariance-dependent variance cost.
Corollary1 certifies non-increasing population MSE under the stated support,
uniform per-channel lattice and gain/budget conditions. Calibration mean
descent alone does not establish that population condition or pointwise safety.

## Relevance and limits

Guaranteed or budgeted quantization correction is established prior, even
when a method changes weights rather than live activations. The inspected
algorithm's calibrated lattice revisions differ from a current-residual
observer or post-GEMM interval projection. Those differences require concrete
novelty and cost comparisons, not a claim that the broader principle is new.
No lightweight online hardware controller, target-chip energy result or
whole-network pointwise guarantee is inferred from this local MSE theorem.
