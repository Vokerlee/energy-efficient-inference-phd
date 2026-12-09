# LeapQuant: Efficient Linear Attention with Accurate Recurrent State Quantization

- Citation key: `pan2026leapquant`.
- Authors: Yi Pan; Haocheng Xi; Kan Zhu; Xingyang Li; Yibo Wu; Mayank Mishra; Hongtao Zhang; William X. Zheng; Baris Kasikci; Song Han; Kurt Keutzer; Rishabh Iyer; Ion Stoica.
- Publication/version: arXiv:2609.38166v1, 2026-09-29; preprint.
- Source: [primary text](https://arxiv.org/html/2609.38166v1).
- Reviewed: 2026-12-09. Focused primary reading: Sections 2 and 3.1–3.4; complete kernel and benchmark audit not performed.

## Mechanism and comparison boundary

Keeps a low-bit boundary state fixed within a token window and buffers
higher-precision updates. Readouts use both; full-state quantization happens
at the boundary. High-precision rank-one compensator tokens capture outliers,
and the residual is smoothed. The method is training-free and requires no
calibration data.

Windowing, structured high-precision corrections and calibration-free recurrent
compression therefore cannot be claimed as new generic ideas. The paper also
tests stochastic rounding; it does not universally remove recurrent error.
Compare against its buffered window protocol rather than only a per-token
write baseline. Reported GPU gains do not establish on-chip array energy or
an arbitrary readout-error guarantee. Results were not reproduced.
