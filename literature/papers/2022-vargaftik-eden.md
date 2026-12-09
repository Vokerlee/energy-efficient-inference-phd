# EDEN: Communication-Efficient and Robust Distributed Mean Estimation for Federated Learning

- Citation key: `vargaftik2022eden`.
- Authors: Shay Vargaftik; Ran Ben Basat; Amit Portnoy; Gal Mendelson; Yaniv Ben-Itzhak; Michael Mitzenmacher.
- Publication: ICML2022, PMLR162, pp.21984–22014.
- Source: [proceedings](https://proceedings.mlr.press/v162/vargaftik22a.html); [primary PDF](https://proceedings.mlr.press/v162/vargaftik22a/vargaftik22a.pdf).
- Reviewed: 2026-12-09; Sections2.2–2.4/3. Complete appendix proofs not audited; no reproduction.

## Mechanism and comparison boundary

Uses shared random rotations, scalar quantization and a live reconstruction
scale. Theorem2.1 gives unbiased reconstruction under the specified random
rotation; Sections2.4/3 connect its error to the scalar quantizer. Thus live
norm-dependent scaling and calibrated-free vector quantization have substantial
prior foundations.

The distributed-mean guarantee uses independent sender randomness. Sharing a
transform across attention keys and feeding results into softmax is a different
use requiring its own argument. Finite scale-rounding error is explicitly
ignored in the reviewed representation discussion.

EDEN is a strong alternative to residual QJL, despite its different application.
Its theory does not directly provide a fixed-array attention implementation,
an arbitrary Hadamard replacement theorem or a final-task energy guarantee.
Rotation, scaling and decoding work must remain visible in hardware comparisons.
