# The 2M Multiplication Algorithm for Complex Matrices

- Citation key: `caday2026twom`.
- Authors: Peter Caday.
- Source: [primary text](https://arxiv.org/html/2609.05419v2), arXiv2609.05419v2,7October2026.
- Reviewed:2026-12-08. Focused primary reading of §§2–3 and INT8 modular reconstruction discussion; not reproduced.

## Mechanism and comparison boundary

Maps Gaussian-integer products to two same-size real products modulo a compatible modulus, then reconstructs real/imaginary results. Exact integer recovery needs enough modulus range. The Ozaki-II extension uses multiple coprime moduli and counts their product computations.

This differs from ordinary Cartesian embedding with doubled K: two real GEMMs per modulus is not automatically two total INT8 issues for arbitrary integer inputs. Compare residue count, component/output bounds, modular preprocessing, reconstruction and fixed output interfaces. Generic two-product complex arithmetic cannot be claimed new. No target-array energy or automatic activation-precision policy is demonstrated by this reading.
