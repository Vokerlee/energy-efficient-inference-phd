# Implementing High-Performance Complex Matrix Multiplication via the 1M Method

- Citation key: `vanzee2020onem`.
- Authors: Field G. Van Zee.
- Source: [author manuscript](https://www.cs.utexas.edu/~flame/pubs/blis6_sisc_rev1.pdf), [published record](https://doi.org/10.1137/19M1282040); SIAM Journal on Scientific Computing42(5),C221–C244,2020.
- Reviewed:2026-12-08. Focused primary reading of author-manuscript §§3.2–3.5/3.7; publication metadata cross-checked. Not reproduced.

## Mechanism and comparison boundary

Encodes complex arithmetic through packed real operands and real microkernels. Packing formats change block dimensions, storage and data movement. Section3.7 explicitly discusses a two-real-product variant for separated real/imaginary output storage.

Thus real embedding, two-component output packing and cache-sensitive method selection are established implementation work. Compare actual dimensions, duplicated operands and memory edges rather than GEMM call counts alone. The paper concerns floating-point CPU implementations; it does not validate our fixed-K INT8 interface, current-scale rules or physical array energy.
