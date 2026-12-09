# STEPQuant: When and Where Errors Matter in Delta-Rule Recurrent State Quantization

- Citation key: `yao2026stepquant`.
- Authors: Bingchen Yao; Haobo Xu; Haokun Lin; Yichen Wu; Ziyu Guo; Renrui Zhang; Zhichao Lu; Zhenan Sun; Ying Wei.
- Publication/version: arXiv:2609.38169v1, 2026-09-29; preprint.
- Source: [primary text](https://arxiv.org/html/2609.38169v1).
- Reviewed: 2026-12-09. Focused primary reading: Sections 2–4 and Appendix C, especially C.2–C.3; allocation optimizer not reproduced.

## Mechanism and comparison boundary

Derives same-input state-error propagation for gated delta updates and
connects retention to error persistence. Precision allocation and FP16 pivot
selection use calibration statistics and remain fixed across requests. Shared
scales are subsequently refitted to the live updated state; calling the whole
method offline would be inaccurate.

Its decode workflow emits the readout before quantizing the new state. This
timing matters when defining which write error affects which output. Lifetime-
aware state precision and sensitivity-weighted row/column fitting are existing
mechanisms. The inspected policy is not a calibration-free per-write bit selector.
That distinction alone establishes neither novelty nor useful hardware savings.
Reported serving results were not reproduced.
