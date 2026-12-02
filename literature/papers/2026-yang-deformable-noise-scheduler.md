# Absorbing Quantization Error by Deformable Noise Scheduler for Diffusion Models

- Citation key: `yang2026deformablenoise`.
- Authors: Mingrui Yang; Wei Huang; Haonan Sheng; Donglin Yang; Jichang Yang; Xin Yu; Huining Yu; Yuzhong Jiao; Zhongrui Wang; Xiaojuan Qi.
- Publication: ICML2026, PMLR306:144835–144865.
- Source: [publisher record and PDF](https://proceedings.mlr.press/v306/yang26aa.html).
- Reviewed: 2026-12-02. **Full-text focused reading**, Sections3–5.1 and AppendixA correction assumptions.

## Mechanism and relevance

Combines calibrated correlation/noise correction with a deformable noise schedule. Quantization-induced variance is interpreted through a timestep shift and rescaling. The analysis covers stochastic/deterministic sampling and flow matching under its noise assumptions.

The reported preparation uses3000COCO prompts to estimate quantization/noise parameters. Tests include LDM,DiT andFLUX; this is not calibration-free runtime range control.

## Transfer boundary

Preserving a modeled marginal distribution differs from reproducing a particular full-precision trajectory. Uncorrelated residuals are not automatically independent; moment correction alone does not prove arbitrary noise Gaussian. This work supplies a relevant scheduler-level comparator, not an inexpensive local hardware confidence gate. Reported speed/quality do not establish energy on a different matrix engine. No numerical experiment was reproduced.
