# Vectorization for Digital Signal Processors via Equality Saturation

- Citation key: `vanhattum2021diospyros`.
- Authors: Alexa VanHattum; Rachit Nigam; Vincent T. Lee; James Bornholt; Adrian Sampson.
- Publication: ASPLOS 2021, 874–886; DOI 10.1145/3445814.3446707.
- Primary: [author paper](https://www.cs.cornell.edu/~asampson/media/papers/diospyros-asplos2021.pdf).
- Reviewed: 14 December 2026. Focused Introduction, Section 3.1, the floating-point accuracy paragraph/Section 3.4, Section 5.2 methodology and Section 6 portability assumptions. Rewrite implementation, validation proofs and experiments were not reproduced.

## Existing apparatus and research boundary

Diospyros uses symbolic lifting, equality saturation and a vector DSL to
search arithmetic and irregular data-movement implementations for small DSP
kernels. Extraction uses an abstract operator/shuffle cost with a strict
monotonicity requirement. Flexible shuffle support is an explicit portability
assumption, rather than a free capability of every accelerator.

The paper clearly separates real-arithmetic rewrite/translation validation
from strict floating-point equivalence. Numerical agreement is evaluated
experimentally. Initial lifting and backend generation remain trusted.
Reported target cycles use a DSP simulator with ideal unit-delay memory;
they do not supply a realistic banked-memory or systolic-array service model.

Hardware-aware graph synthesis and inclusion of data movement are therefore
existing approaches. A new accuracy-preserving synthesis claim still needs
a finite-arithmetic contract, while our feeder/packing/retention claims need
their actual ports, buffers and service costs. The inspected work neither
provides those target-specific guarantees nor proves they are impossible.
