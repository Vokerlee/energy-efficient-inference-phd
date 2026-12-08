# Sampling-Aware Quantization for Diffusion Models

- Citation key: `zeng2026samplingaware`.
- Authors: Qian Zeng and Jie Song and Yuanyu Wan and Huiqiong Wang and Mingli Song.
- Publication/version: CVPR2026; indexed official proceedings PDF excerpts.
- Source: [primary text](https://openaccess.thecvf.com/content/CVPR2026/papers/Zeng_Sampling-Aware_Quantization_for_Diffusion_Models_CVPR_2026_paper.pdf).
- Reviewed: 2026-12-09. Indexed primary excerpts: Sections3.3,4.1–4.3, pages4–6. Direct PDF access failed; complete proofs unread.

## Mechanism and comparison boundary

Mixed-Order Trajectory Alignment uses solver directions at different
sampling nodes to guide quantization. SA-PTQ calibrates block reconstruction;
SA-QLoRA optimizes low-rank adapters and quantizer parameters with trajectory
and directional objectives. Solver-aware quantization and joint sampling/error
optimization are therefore existing mechanisms.

The reviewed training/calibration objectives do not provide an autonomous
hardware precision selector or a per-input accuracy certificate. Indexed
equations are insufficient to establish the assumptions and validity of every
error-bound claim. Full proofs, reported results and implementation costs have
not been independently checked. Compare the prepared objectives separately
from runtime decision work, and do not infer physical energy from bit-operation
counts.
