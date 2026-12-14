# NestQuant: nested lattice quantization for matrix products and LLMs

- Citation key: `savkin2025nestquant`.
- Semyon Savkin; Eitan Porat; Or Ordentlich; Yury Polyanskiy.
  ICML 2025, PMLR 267:53042–53062.
- [Publisher](https://proceedings.mlr.press/v267/savkin25a.html);
  [focused primary version](https://arxiv.org/html/2502.09720v3), 26 July 2025.
- Reviewed 15 December 2026: Sections 2.1/Remark 2.1, 3, 4.1–4.6,
  Algorithms 1–4 and Lemma 4.2 statement. Appendix proofs, CUDA kernels,
  dynamic-programming proof and experiments were not audited or reproduced.

## Existing apparatus and transfer boundary

The method uses nested lattice codebooks, eight-dimensional Gosset blocks,
normalization and several scales. Each current block is encoded and decoded
at candidate scales, then selected by reconstruction error. Layer scale menus
and weight reconstruction use calibration; inference activation encoding is
therefore dynamic despite that preparation. QA-LDLQ incorporates activation
error under a zero-mean, input-independent noise model. Its preparation and
noise premises must accompany any transfer.

This is prior for structured activation quantization and practical nested
lattice matrix products. Runtime activation use, nesting or scale selection
alone cannot establish novelty. Universal finite-source quality ordering,
exact tie/congruence constraints and acquisition costs pose different
questions; this reading does not establish that they are absent elsewhere.
The Gosset parity rule is not the scalar source-grid parity lemma. No target
energy result is inferred. This is a different paper from Xie et al.'s
[integer-nesting NestQuant](2025-xie-nestquant.md).
