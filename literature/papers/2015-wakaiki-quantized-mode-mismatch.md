# Stability analysis of sampled-data switched systems with quantization

- Citation key: `wakaiki2015modemismatch`.
- Authors: Masashi Wakaiki; Yutaka Yamamoto.
- Version: arXiv:1509.00540v1, 2 September 2015.
- Source: [primary text](https://arxiv.org/pdf/1509.00540v1).
- Reviewed 14 December 2026: Introduction, Section II information pattern, Section III-B Definition 3.7 and Theorem 3.8 statement, Section IV Proposition 4.1 statement. Full proofs, randomized construction and experiments were not audited or reproduced.

## Existing mechanism and transfer condition

The paper analyzes quantized sampled-data switched systems using total mode
mismatch duration and relates it to dwell time. The controller receives the
plant mode at sampling instants and holds that sampled mode between them.

Duration-based discrepancy analysis and switching restrictions are therefore
established. That information pattern is essential when transferring a bound:
two numerical controllers retaining different hysteretic modes need not
resynchronize at all, even if neither switches. A minimum dwell constraint
alone cannot certify their resource agreement. This does not contradict the
paper's sampled-mode result or establish a new general control theory.
