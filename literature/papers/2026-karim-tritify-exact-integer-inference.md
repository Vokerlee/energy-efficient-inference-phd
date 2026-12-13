# Deterministic, Reproducible Inference in Exact Integer Arithmetic, and Verifiable Distributed Inference as Its Consequence

- Citation key: `karim2026tritify`.
- Author: Sayed Amir Karim.
- Version: arXiv2611.13730v1, 10 November 2026; preprint.
- Primary: [paper](https://arxiv.org/html/2611.13730v1).
- Reviewed: 14 December 2026. Focused Introduction, Section 2, Sections 3.1–3.4 and Section 4 verification scope. Implementation, distributed protocol and experiments were not independently audited or reproduced.

## Existing apparatus and research boundary

Tritify defines an exact integer inference path with dynamically quantized
activations, specified scales, integer requantization and table nonlinearities.
It uses bounded i64 accumulation as a fast path and an i128 reference, with
reordering/vectorization justified separately from absence of overflow.

The paper distinguishes reproducibility of its own integer computation from
decision fidelity to a floating reference. The latter is measured on probes
and includes exceptions; it is not universal equality of floating intermediates.
The verification section also distinguishes measured maxima from derived
representational bounds. Reported speedups over its scalar oracle do not
establish a throughput advantage over optimized floating inference.

Specified integer semantics, range-based carrier narrowing and deterministic
execution are therefore existing baselines. Emulating a particular truncated
floating matrix instruction on an already quantized operand domain is a
different equivalence question, requiring that instruction's alignment,
retirement and zero rules. That distinction alone does not establish novelty,
cheap runtime guards or target-hardware benefit.
