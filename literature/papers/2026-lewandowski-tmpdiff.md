# TMPDiff: Temporal Mixed-Precision for Diffusion Models

- Citation key: `lewandowski2026tmpdiff`.
- Authors: Basile Lewandowski; Simon Kurz; Aditya Shankar; Robert Birke; Jian-Jia Chen; Lydia Y. Chen.
- Publication: arXiv preprint, 2026; pinned v1.
- Source: [paper](https://arxiv.org/abs/2603.14062v1); [reviewed full text](https://arxiv.org/html/2603.14062v1).
- Reviewed: 2026-12-02. Status: **full-text focused reading**.
- Reading focus: §§2–5.4, focusing on the error ansatz, calibration/search contract and measured versus estimated acceleration.

## Mechanism and relevance

Uses a first-order error-propagation recursion and an empirical additive
precision-schedule ansatz. Calibrated single-timestep precision changes score
candidate schedules. Adaptive bisection samples the offline search; inference
then executes the prepared timestep schedule. Main low-bit experiments use
SVDQuant with a rank-32 correction branch. The Sana experiments concern longer
sampling schedules, not the separate few-step SANA-Sprint checkpoint.

This is a close error-model and precision-allocation comparator. Its
"adaptive" search does not mean autonomous live activation-driven hardware.

## Comparison boundary

Approximate ranking/additivity on the evaluated settings is not a universal
norm-additivity theorem or a calibrated-input-free quality guarantee. General
Taylor/Jacobian propagation formulas are established prior art. A new controller
must differ in causal information, calibration needs and implementation cost,
with final-output validation; neither a formula nor hardware port alone proves
novelty. Low-rank correction and coexisting precisions have explicit costs.
The paper estimates PixArt speed from Sana rather than reporting its efficient
low-bit deployment. Reported results were not reproduced.
