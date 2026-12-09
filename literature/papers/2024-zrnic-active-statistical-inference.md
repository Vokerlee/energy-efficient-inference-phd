# Active Statistical Inference

- Citation key: `zrnic2024active`.
- Authors: Tijana Zrnic; Emmanuel J. Candès.
- Version: arXiv:2403.03208v3, 7 April 2026; first preprint 2024.
- Source: [primary text](https://arxiv.org/html/2403.03208v3).
- Reviewed: 2026-12-10. **Focused full-text reading**: Sections 5–7 and Appendix C; application results and appendix proofs not reproduced.

## Mechanism and boundary

Uses predictions plus inverse-probability-weighted observed residuals. The
sequential predictor and acquisition rule may depend on past observations;
selection probabilities remain explicit. Main confidence intervals are
asymptotic. Appendix C also gives a nonasymptotic, time-uniform extension for
bounded means with known bounds and sampling probabilities bounded away from
zero. Finite-sample mean validity is therefore not a missing capability.

For simulator studies, a cheap score can act as prediction and a paid faithful
score as label. This application alone supplies no new estimator. A local
reference operation on an already changed state is not automatically that
faithful label. Fixed-benchmark versus population targets, legal state replay,
adaptive candidate selection and computation-sharing costs need explicit
analysis. None is proved novel merely because this paper uses other applications.
