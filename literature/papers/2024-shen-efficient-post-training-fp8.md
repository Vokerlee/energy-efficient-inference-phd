# Efficient Post-training Quantization with FP8 Formats

- Citation key: `shen2024efficientfp8`.
- Authors: Haihao Shen; Naveen Mellempudi; Xin He; Qun Gao; Chang Wang; Mengni Wang.
- Publication: MLSys 2024; primary arXiv:2309.14592v2, 31 March 2024. Conference PDF front matter also inspected.
- [Primary source](https://arxiv.org/html/2309.14592v2).
- Focused reading, 14 December 2026: Abstract, Sections 3–3.2 and Table 2; Appendix calibration algorithms, individual-model results and code were not audited or reproduced.

## Existing result and transfer limit

The workflow uses calibrated scaling by default and includes dynamic quantization and mixed FP8 formats in its extended scheme. The authors report selected-model improvements from dynamic scaling, while aggregate E4M3 pass rate in Table 2 is lower for dynamic than static scaling. Runtime adaptation therefore does not imply a universal accuracy advantage.

The paper also reports no additional benefit from tested MSE/KL/percentile range calibration over max scaling in its study. An exact live squared-error observer still needs a distinct purpose and a cost comparison against that simple baseline. This empirical result is not an all-network theorem or a hardware-energy evaluation.
