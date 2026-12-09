# Anytime-valid, Bayes-assisted, Prediction-Powered Inference

- Citation key: `kilian2025anytimeppi`.
- Authors in inspected version: Valentin Kilian; Stefano Cortinovis; François Caron.
- Version: arXiv:2505.18000v2, 24 October 2025.
- Source: [primary text](https://arxiv.org/html/2505.18000v2).
- Reviewed: 2026-12-10. **Focused full-text reading**: Sections 3–5, Theorem 5 and Proposition 3. Supplement proofs and experiments not reproduced.

## Mechanism and boundary

Builds prediction-powered confidence sequences through control variates,
strong Gaussian coupling and optional prior assistance. The general PPI
sequences inspected are **asymptotic**: Theorem 5 controls simultaneous coverage
after a starting index tending to infinity; Proposition 3 states an AsympCS.
It is not a finite-budget guarantee from the first expensive reference query.
Section 5 imposes moment and labelled/unlabelled growth-rate assumptions.

Sequential stopping with inexpensive predictions is established prior work.
Do not silently apply an asymptotic guarantee to a tiny simulator benchmark,
adaptive candidate reuse or state-dependent local reference measurements.
Conversely, do not claim finite bounded-mean inference absent from the field:
Active Statistical Inference already supplies that extension. A new simulator
method needs a specific semantic/cost capability beyond these statistical tools.
