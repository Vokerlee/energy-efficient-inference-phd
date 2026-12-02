# Fixed Point Quantization of Deep Convolutional Networks

- Citation key: `lin2016fixedpoint`.
- Authors: Darryl D. Lin; Sachin S. Talathi; V. Sreekanth Annapureddy.
- Source: [proceedings](https://proceedings.mlr.press/v48/linb16.html); [primary PDF](https://proceedings.mlr.press/v48/linb16.pdf).
- Version: ICML 2016, PMLR 48, pages 2849–2858.
- Reviewed: 2026-12-02. Status: **primary full-text focused reading**.
- Reading focus: Sections 3–4, especially Equations 5–14; experimental claims not reproduced.

## Findings, relevance and limits

Collects weight and activation statistics, chooses fixed-point formats and allocates layer precision using an approximate SQNR model. The derivation drops the product of activation and weight errors and assumes independence for summed products. A convex allocation yields a water-filling solution under a minimum output-SQNR constraint.

This is direct prior art for analytical quantization-noise prediction and precision allocation. Its statistical assumptions and empirical task check remain essential: output SQNR is a surrogate, not a classification guarantee. It does not evaluate SFC versus F2, producer-support masks or a finite-buffer current-block hardware policy. Replacing prepared statistics with live moments alone does not establish novelty. Compare the cost of the observer, stored coefficients, scale selection and complete changed-model quality.
