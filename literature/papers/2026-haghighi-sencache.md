# SenCache: Accelerating Diffusion Model Inference via Sensitivity-Aware Caching

- Citation key: `haghighi2026sencache`.
- Yasaman Haghighi; Alexandre Alahi. arXiv2602.24208v1, 27 February 2026.
- [Primary text](https://arxiv.org/html/2602.24208v1).
- Focused reading, 15 December 2026: Sections 4.1–4.5, equations 5–12 and
  Algorithm 1. Experiments, code and full theoretical dependencies not audited
  or reproduced.

## Mechanism and comparison boundary

The runtime cache rule combines latent drift with timestep drift, weighted
by stored sensitivity estimates. It accumulates change since a refresh and
caps consecutive reuse. The sensitivity table is prepared from directional
finite differences on a small model-specific calibration set.

Thus sensitivity-based per-sample reuse and accumulated-drift control are
already prior. Its first-order approximation includes an unspecified
higher-order remainder; directional calibration is not automatically a
uniform operator-norm upper bound. Treat the runtime score as the declared
predictor, not a deterministic certificate on every live input.

For transfer, account for calibration, cached outputs, drift observation and
refresh work. Reusing an error-budget certificate for a quantizer is a
separate query, whose own regularity and native arithmetic need proof.
