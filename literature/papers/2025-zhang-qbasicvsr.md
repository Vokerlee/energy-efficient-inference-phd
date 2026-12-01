# QBasicVSR: Temporal Awareness Adaptation Quantization for Video Super-Resolution

- Citation key: `zhang2025qbasicvsr`.
- Authors: Zhenwei Zhang; Fanhua Shang; Hongying Liu; Liang Wan; Wei Feng; Yanming Hui.
- Source: [primary text](https://proceedings.neurips.cc/paper_files/paper/2025/file/c17f3035898a7044194fe45c5df6c6e8-Paper-Conference.pdf).
- Reviewed:2026-12-01. NeurIPS2025. Focused full-text reading of Sections3.3–3.5; no reproduction.

## Mechanism and comparison boundary

Combines video-complexity bit adaptation with layer factors fixed during
calibration. Activation ranges use calibrated EMA statistics and subsequent
range refinement; adaptation thresholds are fine-tuned with reference
supervision. Video-dependent decisions remain at inference, so it is neither
fully static nor calibration-free. Recurrent VSR temporal errors motivate
sequence-aware validation, but cannot be assumed identical to bounded
feedforward causal-convolution history. Price motion/gradient calculations
and controller availability separately. Reported calibration/training
resource improvements must not be reinterpreted as accelerator energy.
