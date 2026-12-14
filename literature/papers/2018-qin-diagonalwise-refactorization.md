# Diagonalwise Refactorization: An Efficient Training Method for Depthwise Convolutions

- Citation key: `qin2018diagonalwise`.
- Zheng Qin; Zhaoning Zhang; Dongsheng Li; Yiming Zhang; Yuxing Peng.
- arXiv:1803.09926v1, 27 March 2018.
- [Primary text](https://arxiv.org/pdf/1803.09926v1).
- Reviewed 14 December 2026: Section III, including the mask, grouped construction and training treatment. Experiments and implementations not reproduced.

## Existing operator-preserving baseline

The method embeds depthwise filters in a diagonal masked weight tensor and
uses ordinary convolution implementations. Channel grouping limits redundant
work. Its algebraic rearrangement does not require replacing depthwise
convolution with a newly trained operator.

Use this comparator before claiming that sparse diagonal matrix placement or
choosing channel groups is new. Real-arithmetic equivalence does not guarantee
bitwise floating-point agreement. Historical GPU/framework training speedups
do not establish inference speed or energy on a fixed matrix interface;
weight expansion, packing and a direct vector path still require accounting.
