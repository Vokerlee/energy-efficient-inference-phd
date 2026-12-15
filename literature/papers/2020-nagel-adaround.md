# Up or Down? Adaptive Rounding for Post-Training Quantization

- Citation key: `nagel2020adaround`.
- Authors: Markus Nagel; Rana Ali Amjad; Mart van Baalen; Christos Louizos; Tijmen Blankevoort.
- ICML, PMLR 119:7197–7206, 2020.
- [Primary text](https://proceedings.mlr.press/v119/nagel20a.html).
- Reviewed 2026-12-15: Sections 2–3 and supplementary B; experiments not reproduced.

Already formulates joint rounding as QUBO. Its loss approximation uses Taylor,
convergence and Hessian assumptions; further assumptions yield layerwise MSE.
Soft rounding then supports an offline weight-optimization procedure using data.

Changing the object to current activations does not make quadratic rounding
optimization new. A runtime method must additionally establish affordable
observations, metadata, native actions and decision costs. Layer MSE alone
is not an unconditional task-quality certificate.
