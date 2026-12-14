# Analytical Guarantees on Numerical Precision of Deep Neural Networks

- Citation key: `sakr2017analytical`.
- Charbel Sakr; Yongjune Kim; Naresh Shanbhag. ICML 2017,
  Proceedings of Machine Learning Research 70, 3007–3016.
- [Publication record](https://proceedings.mlr.press/v70/sakr17a.html),
  [primary paper](https://proceedings.mlr.press/v70/sakr17a/sakr17a.pdf).
- Reviewed 15 December 2026: Sections 2.2 and 2.4, equation (7),
  Theorem 1 and its main-text sketch/discussion through the estimation-set
  procedure. Supplement, Theorem 2 proof and experiments were not audited
  or reproduced.

## Established method and assumptions

The paper relates fixed-point precision to classification mismatch through
activation/weight perturbations and output-margin derivatives. The inspected
analysis models quantization noise as independent uniform variables and
neglects cross-products in its Taylor model. Its second-order bound uses
variance and a probabilistic inequality. A forward/backward pass on an
estimation set provides the derivative and margin quantities.

This establishes an important analytical-precision baseline. The assumptions
do not give a deterministic ordering of two quantizers' receiving errors for
every representable input. A decreasing model-based bound must be distinguished
from pointwise monotonicity of actual errors, and a classification mismatch
criterion from local squared product error. The estimation set and derivative
acquisition are paid preparation, not a calibration-free hardware observer.
No native accelerator arithmetic, physical energy model or automatic proof
of the approximation assumptions was reproduced.
