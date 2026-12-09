# TurboQuant: Online Vector Quantization with Near-optimal Distortion Rate

- Citation key: `zandieh2025turboquant`.
- Authors: Amir Zandieh; Majid Daliri; Majid Hadian; Vahab Mirrokni.
- Version: arXiv2504.19874v1, 28 April2025; this review pins the arXiv version rather than a later conference manuscript.
- Source: [primary text](https://arxiv.org/html/2504.19874v1).
- Reviewed: 2026-12-09; Sections1.1/2.2/3.1–3.2, Lemma4 and Algorithm2. No reproduction or complete proof audit.

## Mechanism and comparison boundary

The MSE path rotates vectors and applies scalar codebooks. The inner-product
path spends one fewer bit on that approximation, then encodes its residual
with QJL signs and a norm. Residual correction and online data-oblivious
quantization are therefore explicit prior mechanisms.

Lemma4 bounds the Gaussian estimator variance. Its unbiasedness objective
differs from minimum reconstruction MSE. Section4.1 also distinguishes the
methods empirically; neither objective alone certifies final task quality.

Compare direct same-budget quantization and EDEN scaling before selecting a
residual branch. Packed sign bits are not native FP8 operands: query transforms,
residual norms, decoding and compatible scales remain implementation work.
The reviewed algorithms do not establish that correction fits unused reduction
coordinates of a particular array or saves total chip energy.
