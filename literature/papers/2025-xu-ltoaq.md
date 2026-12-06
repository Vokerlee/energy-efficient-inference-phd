# LT-OAQ: Learnable Threshold based Outlier-Aware Quantization and its Energy-Efficient Accelerator for Low-Precision On-Chip Training

- Citation key: `xu2025ltoaq`.
- Authors: Qinkai Xu; Yijin Liu; Yuan Meng; Yang Chen; Yunlong Mao; Li Li; Yuxiang Fu.
- Publication: DATE2025; [author PDF](https://ylmao.github.io/papers/ltoaq.pdf).
- Reading: primary §§III–V on2026-12-07; unreproduced.

## Mechanism and comparison boundary

Thresholds learn with weights through gradients. Runtime quantization observes maxima, shifts detected outliers and stores run-length indices. Adjacent systolic PEs fuse for normal/outlier products; dual-outlier cases use temporal reuse. This is actual hardware-supported conversion, not merely an offline algorithm.

Compare observer cost, exception metadata and extra work under dense outlier bursts. Learned thresholds differ from calibration-free inference admission. Evaluation uses RTL synthesis and DnnWeaver2 simulation with small vision training tasks, not measured silicon or current generative inference. Generic outlier shifting and PE adaptation are established prior art.
