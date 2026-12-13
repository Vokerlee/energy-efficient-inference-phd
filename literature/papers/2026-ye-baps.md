# BAPS: A Fine-Grained Low-Precision Scheme for Softmax in Attention via Block-Aware Precision reScaling

- Citation key: `ye2026baps`.
- Authors: Zisheng Ye, Xiaoyu He, Maoyuan Song, Guoliang Qiu, Chao Liao, Chen Wu, Yonggang Sun, Zhichun Li, Xiaoru Xie, Yuanyong Luo, Hu Liu, Pinyan Lu and Heng Liao.
- Version: arXiv2602.02071v1,2February2026; preprint.
- Source: [primary text](https://arxiv.org/html/2602.02071v1).
- Reviewed13December2026: Sections3.1–3.4, Algorithm1 and experimental-configuration paragraph. HiF8 implementation, code and outcomes were not reproduced.

## Existing mechanism and comparison boundary

Already couples low-precision exponentials, earlier score subtraction on matrix
hardware and8-bit matrix-to-vector transfers. Algorithm1 uses selected initial
tiles, a runtime maximum-range test and a configured restart threshold to
recompute problematic scores at higher precision. Integral ceiling maxima give
dyadic denominator/output rescaling, explicitly following Softermax.

This is actual input-dependent precision recovery, not only an offline layer
bit assignment. Its shifted low-precision scores can remain positive below
the restart threshold; a weight bound of one is not automatic. A new retained
state must specify its own source range, quantizer and multiplication semantics.
Final-code preservation does not imply preservation of all online accumulators.
Earlier narrow transfers require a corresponding hardware interface; they do
not reduce traffic on an unchanged128-FP32 result port by themselves.
