# Fast Quantizing and Decoding Algorithms for Lattice Quantizers and Codes

- Citation key: `conway1982latticedecoding`.
- Authors: J. H. Conway; N. J. A. Sloane.
- Publication: IEEE Transactions on Information Theory28(2),227–232,March1982; DOI10.1109/TIT.1982.1056484.
- Source: [author-hosted primary PDF](https://neilsloane.com/doc/Me83.pdf).
- Reviewed: 2026-12-06. **Full-text focused reading**, SectionsIII–V, Algorithms1–3 and definitions of D_n/cosets. Reported implementations were not reproduced.

## Mechanism and relevance

Nearest-integer rounding solves the unconstrained integer-lattice problem. For D_n, integer coordinates must have even total: ordinary rounding or a change in one coordinate supplies a nearest point. For a union of cosets, decode each translated input and choose the closest result.

This is established machinery for parity-constrained preparation. A convolution filter whose transformed coefficients must remain integral can impose congruences on spatial coefficients. Mapping that particular constraint to scaled D_n cosets is an application requiring its own checked derivation, not a new decoding principle.

## Comparison boundary

The paper does not address neural inference, Winograd filters, activation adaptation or systolic scheduling. Its unconstrained nearest-point guarantee does not incorporate an additional box on transformed coefficients. A bounded candidate search must reject out-of-range points or use a validated fallback; it cannot inherit global bounded optimality. Offline weight preparation cost, inference quality and physical storage/ports remain separate measurements.
