# Finer is Better (with the Right Scaling)

- Clemens Schaefer and Gil Tabak; arXiv:2605.08565v2, revised 8 June 2026.
- Citation key: `schaefer2026finerscaling`.
- [Primary version inspected](https://arxiv.org/pdf/2605.08565v2).
- Focused reading, 15 December 2026: Sections II/III-A and the hardware-tradeoff paragraph in III-B. Experiments not reproduced.

## Relevant scope

The study compares scale-zero prevention, target-4/target-6 selection,
hierarchical scales and brute-force scale search. Scale encoding and selection
both influence the small-block anomaly.

The authors warn that evaluating two candidate errors may be costly for
dynamic activations. This is not a matched timing comparison with Four Over
Six's reported CUDA kernel. Source MSE, model quality and observer cost need
separate comparisons with the actual scale pipeline.
