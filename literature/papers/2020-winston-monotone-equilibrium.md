# Monotone operator equilibrium networks

- Citation key: `winston2020mondeq`.
- Authors: Ezra Winston; J. Zico Kolter.
- Publication: NeurIPS 2020; inspected arXiv2006.08591v2, revised 3 May 2021.
- Source: [primary PDF](https://arxiv.org/pdf/2006.08591v2).
- Reading: Sections 3.1–3.4, Algorithms 1–2, structured implementations and efficiency discussion, 2026-12-12; unreproduced.

## Mechanism and comparison boundary

An affine transformation followed by a proximal activation defines an implicit
layer. A weight parameterization makes the corresponding inclusion strongly
monotone, giving a unique equilibrium. This does not make the undamped neural
map contractive.

Forward–backward and Peaceman–Rachford splitting are established solvers.
The latter prepares a reusable linear resolvent; preparation and its repeated
application must be charged. Convolutional implementations exploit particular
structure, including circular convolution for Fourier inversion. Arbitrary
padding does not inherit that implementation automatically.

This supplies relevant dense and convolutional baselines for adaptive
numerics. Compare against strong splitting solvers rather than only plain
Picard iteration. The paper does not establish a runtime activation-precision
policy or finite-arithmetic bounds for another device.
