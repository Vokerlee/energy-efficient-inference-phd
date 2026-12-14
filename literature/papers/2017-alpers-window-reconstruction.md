# Reconstructing Binary Matrices under Window Constraints from Their Row and Column Sums

- Citation key: `alpers2017windowreconstruction`.
- Andreas Alpers and Peter Gritzmann. *Fundamenta Informaticae* 155(4),
  321–340, 2017; [journal record](https://journals.sagepub.com/doi/abs/10.3233/FI-2017-1588).
- Primary: [arXiv:1702.06121v1](https://arxiv.org/html/1702.06121v1),
  20 February 2017; DOI 10.3233/FI-2017-1588.
- Reviewed 14 December 2026: abstract, Introduction, Section 2 definitions,
  Theorems 1–2 statements. Proofs, later overlapping-window extensions and
  algorithms were not audited or reproduced.

## Mechanism and transfer

The reconstruction problem combines row/column sums with window counts and
pattern restrictions. Its complexity changes with those restrictions; the
main formulation uses a partition into non-overlapping square blocks.

This establishes an adjacent consistency/complexity baseline for count
observations. Its hardness results do not automatically apply to translated
3×3 convolution windows without row/column measurements. Numerical controller
arithmetic, source acquisition and accelerator cost require separate models.
