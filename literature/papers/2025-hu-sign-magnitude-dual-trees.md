# A Precision-Scalable Accelerator with Sign-Magnitude Representation and Dual Adder Trees

- Citation key: `hu2025signmagnitude`.
- Authors: Xianghong Hu; Chaoming Yang; Xueming Li; Rongfeng Li; Yuanmiao Lin; Shansen Fu; Hongmin Huang; Shuting Cai; Xiaoming Xiong.
- Source: [primary text](https://doi.org/10.1145/3767336).
- Reading: Publisher-indexed method excerpts4.4/4.4.1 and evaluation scope,2026-12-07; direct PDF not read; unreproduced.

## Mechanism and comparison boundary

SM-PE separates sign/magnitude and uses dual positive/negative adder trees,2/4/8-bit modes and bit-column sparsity. Method excerpts describe DoReFaLike weight adaptation during training with cross-validated thresholds. The precise live activation-packet selection rule remains unverified here.

This is direct precedent for combining representation, precision and bit sparsity in hardware. A signedness switch or bit-zero count alone is not new. Reported efficiency follows synthesis/power analysis and process scaling, not measured silicon. Current-row range decisions require a separate comparison; do not classify the entire architecture as offline merely from its weight algorithm.
