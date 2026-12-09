# You Only Convert Twice: Ozaki Scheme II for Chained Tensor Mode Products

- Citation key: `ren2026converttwice`.
- Authors: Xuanzhengbo Ren.
- Version: arXiv:2610.05059v1, 2026-10-04; preprint.
- Source: [primary text](https://arxiv.org/html/2610.05059v1).
- Reviewed: 2026-12-09. Focused primary reading: 4.2–4.4 and 5.2–5.3; complete planner proofs and kernels not audited.

## Mechanism and comparison boundary

Keeps tensor-mode-product intermediates in residue form. Rescaling drops
moduli with a local rounding error; base extension restores range without
restoring lost precision. Preparation chooses significand bits and a drop
schedule from operators, contraction order and range bounds; prepared plans
are reused. GPU kernels combine INT8 products with modular reductions.

Persistent residue execution, range planning and conversion amortization are
already implemented mechanisms. The work targets linear tensor contractions,
not an arbitrary neural graph with nonlinear consumers or a live hardware
activation-range selector. Stored residues remaining valid does not guarantee
the intended integer lies in the reconstruction interval. Reported GPU results
do not establish fixed-array energy or target arithmetic equivalence; none
was reproduced.
