# Sign–magnitude geometry through ReLU and RMSNorm

- Citation key: `dong2026signmagnitudegeometry`.
- Author: Lei Dong.
- Version: arXiv:2605.18933v1, 18 May 2026; preprint.
- Source: [primary text](https://arxiv.org/html/2605.18933v1).
- Reading: 2026-12-11, focused Sections 2.2–2.4, 4, 7.1 and 10.3; no full asymptotic-proof audit or experiment reproduction.

## Mechanism and scope

Separates radial and transverse perturbations under ideal RMSNorm and studies
sign-versus-magnitude weight perturbations through a two-layer ReLU block.
The asymptotic ratio assumes Gaussian weights, delocalized inputs and a
specified perturbation regime. The paper reports failure of its proposed
depth-compounding explanation.

This is direct prior for consumer-dependent error geometry. It does not
provide a current-input activation-width controller, fixed-array cost model,
or a general guarantee for gated activations, residual graphs and regularized
finite normalization. Its ideal derivative is not an implemented observer.
