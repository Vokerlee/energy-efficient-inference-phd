# Randomized Automatic Differentiation

- Citation key: `oktay2021rad`.
- Deniz Oktay, Nick McGreivy, Joshua Aduol, Alex Beatson,
  Ryan P. Adams. ICLR 2021.
- [Primary text](https://arxiv.org/pdf/2007.10412), v2, 13 March 2021.
- Focused reading, 15 December 2026: Sections 3.1–3.3, including matrix
  injection, independence and variance qualifications. Path-sampling appendix
  proofs, implementations and experiments unaudited.

## Existing apparatus and transfer boundary

Randomizing the linearized derivative graph trades memory for gradient
variance. Independent random matrix injections support a mean guarantee;
the inspected discussion warns that variance can grow with depth.

Stochastic derivative recovery is established. Approximate forward states,
correlated choices, native rounding and physical service require separate
analysis. An unbiased estimator alone guarantees neither useful variance
nor accelerator energy savings. No implementation was reproduced.
