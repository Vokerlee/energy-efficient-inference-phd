# Precision Switching Schedule for Efficient Control Implementations

- Citation key: `banerjee2026precisionscheduling`.
- Authors: Debarpita Banerjee; Debasmita Lohar; Sumana Ghosh.
- Version: arXiv:2603.00616v1, submitted 28 February 2026.
- Sources: [primary metadata](https://arxiv.org/abs/2603.00616v1); [primary text](https://arxiv.org/pdf/2603.00616v1).
- Reviewed 14 December 2026: Introduction and Sections 2–3.1, including Table 1 and Figures 2–3. Later error-bound construction, full optimization, proofs and experiments were not independently audited or reproduced.

## Existing mechanism and comparison boundary

The paper synthesizes floating-point precision schedules for a known linear
plant/controller, reference changes and horizon. Its MIQP combines execution
time and LQR cost, with settling-band constraints and precomputed roundoff
bounds. Switching is restricted to prepared intervals; runtime execution of
a synthesized schedule is distinct from online statistics-driven selection.

Precision, evolving state, quality constraints and computation cost already
have a joint formulation. Our application therefore needs more than placing
those terms in one objective. The inspected formulation does not itself
supply an observer for hidden reference guard categories or a four-execution
resource-comparison certificate. That is a scoped reading, not a proof of
absence from all precision-aware control research. GPU controller timings
must not be used as accelerator-array energy prices.
