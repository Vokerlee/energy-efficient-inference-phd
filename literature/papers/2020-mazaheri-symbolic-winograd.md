# Accelerating Winograd Convolutions using Symbolic Computation and Meta-programming

- Citation key: `mazaheri2020symbolicwinograd`.
- Authors: Arya Mazaheri; Tim Beringer; Matthew Moskewicz; Felix Wolf; Ali Jannesari.
- Publication: EuroSys 2020, 14 pages; DOI 10.1145/3342195.3387549.
- Primary source: [author manuscript](https://apps.fz-juelich.de/jsc-pubsystem/aigaion/attachments/2020_accelerating_winograd_mazaheri.pdf-e01078754d22d494e15491dce0eeaf95.pdf).
- Reviewed: 2026-12-02. Focused full-text reading: Sections 3.1–3.3 and 4.1–4.2; no reproduction.

## Mechanism and comparison boundary

Uses rational symbolic transforms, factorization and common-subexpression elimination to generate GPU kernels. Prepared variant tuning and fused/non-fused implementations address resource limits. Numerical point selection uses random-input comparisons with FP64 direct convolution.

Transform simplification and algorithm tuning are established. This source does not establish a current-input integer controller or prove safe precision switching. Compare optimized transform recipes, intermediate storage and rounding changes; a reduction against dense transformation products is insufficient. Our assessment: shared descriptors need explicit alias checks, bounded execution and complete-model validation, rather than a generic common-subexpression novelty claim.
