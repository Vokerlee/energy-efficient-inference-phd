# Precision-Induced Miscalibration: Understanding and Correcting Confidence Distortion in Quantized Neural Networks

- Citation key: `gu2026precisionmiscalibration`.
- Authors: Jiawei Gu; Fengyuan Nie; Hao Tang; Yanpeng Sun.
- Publisher record: ICML 2026, PMLR 306:37158–37194.
- Source: [primary publisher record and abstract](https://proceedings.mlr.press/v306/gu26j.html).
- Reviewed: 2026-12-11. **Publisher-abstract reading only**. Linked PDF retrieval failed and OpenReview required browser verification. Derivations, exact algorithm, software and results have not been independently inspected or reproduced.

## Reported mechanism and reading boundary

The abstract reports precision-dependent distortion of prediction confidence
and proposes sample-adaptive temperature scaling, named PACS. It describes
a logit-norm risk proxy and evaluation across precision formats and modalities.

This is relevant prior for treating a cheap confidence signal as something
that can itself change under quantization. It motivates validating the
observer in the arithmetic and policy where it is used. It is not evidence
that confidence equals numerical error or that temperature correction chooses
activation precision before a matrix product.

The abstract does not establish a per-input error certificate, complete
hardware costs or a calibration-free precision selector. No conclusion about
the full paper's mathematical assumptions is made from the abstract alone;
its uninspected logit-norm formulas must not be used as established premises.
