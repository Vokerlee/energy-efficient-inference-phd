# Joint Branch-Space Transform Coding for Diffusion Activation Quantization with Classifier-Free Guidance

- Citation key: `jiang2026gcbt`.
- Authors: Mingrun Jiang; Yuejia Liu; Zishan Shao; Ting Jiang; Qinsi Wang; Hancheng Ye; Yixiao Wang; Rui-Feng Wang; Kangning Cui; Yixuan Chen; Fan Yang; Xiang Cheng; Hai Li; Yiran Chen.
- Version: arXiv2610.00930v1,1October2026; preprint.
- Source: [primary text](https://arxiv.org/html/2610.00930v1).
- Reviewed: 2026-12-06. Status: **focused primary reading**, §§3.1–3.4,4.3 and AppendixC; proof and reported benchmarks not reproduced.

## Mechanism and comparison boundary

GCBT derives per-layer orthogonal branch rotations from calibrated2×2 uncentered
moments and the guidance direction. Its closed-form optimum concerns an
equal-rate noise surrogate that omits cross-coordinate error. Runtime applies
the prepared rotation around shared projections; it does not estimate a new
basis from each current activation block.

The work already exploits CFG error geometry and branch transforms. A live
hardware variant would still need a useful difference, charged observation and
pairing, and task evidence. Surrogate optimality is not a network guarantee;
GPU overhead is not target energy. Active matched two-branch CFG is required;
distilled/single-pass and dynamically varying CFG schedules were not studied.
