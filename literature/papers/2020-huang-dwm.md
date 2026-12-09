# DWM: A Decomposable Winograd Method for Convolution Acceleration

- Citation key: `huang2020dwm`.
- Authors: Di Huang; Xishan Zhang; Rui Zhang; Tian Zhi; Deyuan He; Jiaming Guo; Chang Liu; Qi Guo; Zidong Du; Shaoli Liu; Tianshi Chen; Yunji Chen.
- Publication: AAAI 2020, pp. 4174–4181; inspected arXiv:2002.00552v1.
- Source: [primary text](https://arxiv.org/html/2002.00552v1).
- Reviewed: 2026-12-09. **Focused full-text reading**: decomposition, backward aggregation and experimental setup; results not reproduced.

## Mechanism and boundary

Splits large filters into small-filter convolutions and separates strided
subsequences before applying small Winograd kernels. Backward propagation
aggregates component outputs while retaining spatial-domain trainable weights.
This supplies an existing decomposition comparator.

It does not establish exact reuse of independently quantized F4 products
when refining a completed region into F2 tiles. Kernel decomposition,
spatial output refinement and finite-arithmetic reconstruction are distinct
contracts. Its real-algebra equivalence is not a bitwise equivalence theorem
for separately rounded transforms, scales or accumulators. The inspected
FLOP/numerical evaluation cannot price finite array ports, retained products
or repeated weight contexts on another accelerator. This bounded comparison
does not imply that every progressive Winograd variant is novel.
