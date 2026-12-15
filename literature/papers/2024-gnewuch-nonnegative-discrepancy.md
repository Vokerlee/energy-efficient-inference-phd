# Computable error bounds for quasi-Monte Carlo using points with non-negative local discrepancy

- Citation key: `gnewuch2024nnld`.
- Authors: Michael Gnewuch; Peter Kritzer; Art B. Owen; Zexin Pan.
- Publication: Information and Inference 13(3), iaae021, 2024; DOI 10.1093/imaiai/iaae021.
- Source: [primary manuscript, arXiv v2](https://arxiv.org/html/2309.04209v2).
- Reviewed: 2026-12-15. **Focused primary reading:** Sections 2.2–2.3 definitions/endpoint discussion, Theorem 1 statement and proof opening, Section 5.1 construction and Section 5.2/Theorem 2 and Corollary 3 with proofs. Later discrepancy-quality proofs and implementations were not audited.

## Relevant existing apparatus and boundary

Association explains one-sided discrepancy of permutation digital nets. The paper also gives computable integration envelopes under complete-monotonicity assumptions. Positive dependence and its use in numerical guarantees are established apparatus.

For packed rounding, first bound how much the actual joint law changes the receiving observable. Exact independence may be stronger than a stated quality budget needs. The integration theorem cannot directly certify an arbitrary signed neural quadratic error; its integrand and endpoint assumptions must be checked. No converter, model result or device cost was reproduced.
