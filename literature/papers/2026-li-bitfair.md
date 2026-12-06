# BitFair: A 12-nm Bit-Serial CNN Accelerator with Learnable Early Termination and Adaptive Bit Ordering for Ultra-Low-Power XR Vision

- Citation key: `li2026bitfair`.
- Authors: Ang Li; Chang Gao.
- Publication: arXiv2607.05445v2, 10 August2026.
- Source: [primary text](https://arxiv.org/html/2607.05445v2).
- Reviewed: 2026-12-06. Focused full-text reading: SectionsIII, IV and V-A2.

## Mechanism and comparison

A bit-serial CNN evaluates partial sums across input positions before advancing to the next weight bit. Learned per-layer thresholds predict whether ReLU will zero the final output. Differentiable threshold training and calibration-data greedy bit ordering prepare the runtime controller.

Thus partial-result early termination is established hardware/software codesign. It differs from a local, calibration-free bound on a nonzero matrix result; that narrower distinction alone does not establish novelty. ReLU-zero prediction cannot be assumed effective for SiLU/GELU generative blocks.

## Evidence boundary

Hardware results use Verilog synthesis, place-and-route and post-layout power analysis with simulated activity. They are not measurements of newly fabricated silicon. Workloads emphasize sparse or low-resolution XR perception, explicitly distinguished from compute-heavy high-resolution inference. Reported bit-serial savings cannot be transferred to our parallel array or photonic setup costs.
