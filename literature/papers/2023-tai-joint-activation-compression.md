# Joint Optimization of Dimension Reduction and Mixed-Precision Quantization for Activation Compression of Neural Networks

- Citation key: `tai2023jointactivation`.
- Authors: Yu-Shan Tai; Cheng-Yang Chang; Chieh-Fang Teng; Yi-Ta Chen; An-Yeu Wu.
- Publication: IEEE TCAD42(11),4025–4037,2023; DOI10.1109/TCAD.2023.3248503.
- Source: [primary source](https://access.ee.ntu.edu.tw/files/journals/%282023%29Joint_Optimization_of_Dimension_Reduction_and_Mixed-Precision_Quantization_for_Activation_Compression_of_Neural_Networks.pdf).
- Reviewed:2026-12-04. Full-text focused reading: SectionsIII–V, especiallyIV-A/C and deployment/search distinction.

## Mechanism and comparison boundary

The framework jointly chooses transformed activation dimensions and groupwise precision. PCA channel ordering, greedy dimension reduction, sensitivity-based grouping, outlier reassignment and learnable clipping/precision interact during search. Its dynamic bit-width searching changes candidate branches during training; the fine-tuning phase fixes groups and precision parameters.

This establishes joint activation dimension/precision optimization, including memory-oriented loss, as prior art. It does not demonstrate a lightweight per-input hardware error-budget controller. Conversely, its training-based preparation does not rule out a distinct hardware contribution. Compare complete quality/storage tradeoffs rather than presenting a generic combination as novel. Reported average bits and software experiments are not measured array transactions or energy.
