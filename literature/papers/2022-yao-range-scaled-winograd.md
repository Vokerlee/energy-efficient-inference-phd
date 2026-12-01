# Quantized Winograd Acceleration for CONV1D Equipped ASR Models on Mobile Devices

- Citation key: `yao2022rsq`.
- Authors: Yiwu Yao; Chengyu Wang; Jun Huang.
- Publication: ICASSP2022,4803–4807; DOI10.1109/ICASSP43922.2022.9746285.
- Primary source: [full text](https://chywang.github.io/papers/icassp2022.pdf).
- Reviewed: 2026-12-01. Focus: Sections2–3 and evaluation scope in4.

## Contribution and comparison boundary

RSQ explicitly bounds pre-transform codes to avoid INT8 overflow:
activations use[-63,63], and weights use[-42,42]. The training method
combines learned step sizes with an auxiliary quantization loss. Deployment
splits long one-dimensional kernels into F(2,3) groups plus ordinary GEMMs
for remaining taps, then sums partial outputs. MNN/mobile ASR experiments
include end-to-end word error and runtime.

This directly overlaps reduced pre-transform precision plus integer fast
filtering. Neither A7 nor the weight range42 is a new mechanism. Prepared
QAT scales differ from choosing a current row/K/N format using legal-width
and useful-work conditions. A new live policy still needs comparison with
this trained baseline; absence of the same array implementation would not
remove its relevance. Mobile CPU measurements do not measure our array or
memory energy. Published results were not reproduced here.
