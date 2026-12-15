# Matryoshka Quantization

- Citation key: `nair2025matquant`.
- Pranav Ajit Nair; Puranjay Datta; Jeff Dean; Prateek Jain; Aditya Kusupati.
  ICML, PMLR 267:45484–45506, 2025.
- [Published record](https://proceedings.mlr.press/v267/nair25a.html).
- Text reviewed: [arXiv v3](https://arxiv.org/html/2502.06786v3),
  Section 3.1 equations 1–3 and Section 3.2 through equation 6 and the
  interpolative-slicing description, 15 December 2026. Appendix details,
  training results and code were not independently audited or reproduced.

## Mechanism and comparison boundary

Jointly optimizes multiple weight precisions using a shared integer
representation. Its slicing operation rounds, clamps and rescales selected
integer bits. It works with QAT and OmniQuant and supports intermediate
precision extraction.

## Relevance

This is direct prior for constructing nested representations rather than
retaining independent models. Its defined sliced values should not be
substituted for fresh symmetric nearest-even quantization of an unchanged
activation with a separately fitted scale at each width. Changing that
numeric contract can be a useful solution, but requires matched quality,
training and execution comparisons. Slicing alone does not guarantee
source-relative code equality, a safe runtime selector or hardware savings.
