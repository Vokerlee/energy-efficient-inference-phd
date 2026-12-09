# Gaussian Variant of Freivalds' Algorithm for Efficient and Reliable Matrix Product Verification

- Citation key: `ji2017gaussianfreivalds`.
- Authors: Hao Ji; Michael Mascagni; Yaohang Li.
- Version: arXiv:1705.10449v1, 30 May 2017.
- Sources: [record](https://arxiv.org/abs/1705.10449v1); [NIST-hosted manuscript](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=918706).
- Reviewed: 2026-12-09; primary Sections 3–4.3, algorithms 1–2 and theorem statements/proofs. Implementation not reproduced.

## Mechanism and comparison boundary

Verifies a candidate product using three matrix-vector computations instead
of recomputing the full product. Gaussian probes give a measure-zero false
positive set in exact arithmetic. Section 4.3 separately analyzes a nonzero
comparison threshold, with miss probability depending on the residual and
arithmetic uncertainty. Continuous exact-arithmetic probability zero must not
be transferred directly to finite samplers and rounded projections.

This establishes random residual verification as prior art. Its identity
concerns the algebraic product `AB`, not an arbitrary hardware-specific rounded
reduction. A reference simulator can intentionally differ from `AB`; such a
checker then requires a separate valid reference-arithmetic error allowance.

Current quantizer margins, predetermined refinement families and preservation
of complete discrete state are distinct comparison questions, not established
novelty. Repeated probes and candidate correction must account for dependence;
a fixed-input theorem does not automatically cover feedback-selected residuals.
