# Contraction-Gauge Preconditioning for Quantized Matrix Multiplication

- Citation key: `sao2026gauge`.
- Piyush Sao; Narasinga Miniskar; Pedro Valero-Lara; Keita Teranishi; Sudip Seal.
- arXiv:2607.18745v1, 21 July 2026.
- [Primary text](https://arxiv.org/html/2607.18745v1).
- Reviewed 14 December 2026: Sections 3.1–3.3, Theorem 4.2 and its premises,
  deterministic worst-case discussion, Remark 9.3, Appendix B opening assumptions.
  Full proofs, implementations and experiments were not independently audited.

## Existing apparatus and transfer conditions

The framework couples product-preserving transforms, quantization error and
the number of quantized operand copies. Independent unbiased errors give an
exact expected product-error identity including simultaneous operand errors.
Bounded positive diagonal transforms admit geometric programming.

The paper explicitly distinguishes deterministic worst-case weighting and
shows that deterministic rounding can reverse a transform ranking predicted
by dither. It already provides a unifying apparatus, not merely an isolated
algorithm. Runtime information acquisition, finite native execution and
per-instance guarantees require additional contracts; their absence does not
make the general representation/error/reuse principle new.
