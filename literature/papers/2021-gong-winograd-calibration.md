# Method and apparatus for keeping statistical inference accuracy with 8-bit Winograd convolution

- Citation key: `gong2021winogradcalibration`.
- Inventors: Jiong Gong; Haihao Shen; Xiao Dong Lin; Xiaoli Liu. Original assignee: Intel.
- Publication: US20210350210A1,2021-11-11; disclosed priority2018-07-30.
- Source: [published technical disclosure](https://patents.google.com/patent/US20210350210A1/en).
- Reviewed: 2026-12-06. **Focused full-text technical reading**, quantization functions/equations1–5 and calibration/deployment flows Figures2–6. No legal analysis or implementation reproduction.

## Mechanism and relevance

A pretrained FP32 model and calibration dataset supply spatial and transformed activations and weights. Maximum-based calibration derives transformed-domain scales, which are saved with the optimized model. The disclosed addition function dequantizes operands, adds in FP32, then requantizes. Thus describing a procedure as INT8 Winograd does not alone establish an entirely integer transform/inverse datapath.

## Comparison boundary

Prepared scale ratios and calibration-based INT8 Winograd are established technical disclosures. The examined flow does not demonstrate current-window hardware range adaptation or bit-identical switching between direct convolution and Winograd. Calibration-free execution, exact integer accumulation, intermediate requantization and output quality require explicit separate comparisons. The document's qualitative performance statements do not measure energy or timing for the target array. Its naming of the convolution method is retained only in the bibliographic title; do not conflate small-tile convolution with general fast matrix multiplication.
