# MFSA: A Multi-Format Systolic Array with Native Micro Scaling Support

- Citation key: `wang2026mfsa`.
- Authors: Jiayi Wang; Kearnan Bishop; Ang Li.
- Publication: author preprint2610.19645v1,14October2026.
- Source: [primary record/text](https://arxiv.org/html/2610.19645v1).
- Reviewed:2026-12-04; focused access scope below.

## Mechanism and comparison boundary

Focused primary reading: abstract and SectionsII-A/B, with OBSR mechanism taken from the introduction/abstract rather than a complete numerical proof. The weight-stationary array packs narrower operands into shared links and retains a wide FP32/INT32 partial-sum cascade. Per-tile sideband format control configures the shared dot-product datapath.

Online Block-Scale Rebasing adjusts the running state at block boundaries instead of adding a second cross-block accumulation path. This is genuinely runtime scale-dependent arithmetic; it does not by itself supply a policy that estimates activation ranges or selects precision from lightweight current-input statistics. Do not infer bit identity across arbitrary scales/formats from reported numerical closeness or a mode-invariant wire width.

Use as a recent baseline for shared format hardware, packed operand bandwidth, block scaling and retained accumulation state. Its technology-specific implementation estimates and real-trace tests are not our target energy or full-network quality. Integer versus floating accumulation and format transitions need explicit contracts before transferring the mechanism.
