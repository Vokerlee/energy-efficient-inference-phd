# Boost Post-Training Quantization via Null Space Optimization for Large Language Models

- Citation key: `zhao2025q2n`.
- Authors: Jiaqi Zhao; Miao Zhang; Weili Guan; Liqiang Nie.
- Version: arXiv:2506.11044v1; displayed record21May2025.
- Source: [primary text](https://arxiv.org/html/2506.11044v1).
- Reviewed: 2026-12-12. **Focused primary reading**: Sections3.1–3.3, Equations1–8 and the approximate projection discussion. Full appendix proofs and experiments not audited.

## Mechanism and comparison boundary

Q2N projects weight perturbations toward the low-energy subspace of a
calibration activation covariance. A prefix/suffix eigenvalue-energy rule
approximates the null space. A regularized least-squares fit then replaces
the desired matrix correction with channel-scale adjustments.

The selected subspace is approximate; the practical scale fit minimizes a
residual rather than enforcing an exact projection identity. It therefore
does not establish zero error for every future activation. Calibration null
space and the exact kernel of a fixed receiving operator are different objects.

Null-space-guided error treatment and projection-to-scaling fitting are prior.
Any live activation specialization must compare its actual code, preparation,
metadata, finite arithmetic and matrix dataflow. Merely changing the operand
or calling the algorithm online does not establish a new contribution.
