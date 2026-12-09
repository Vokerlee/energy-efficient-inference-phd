# Energy-Efficient Visual Inspection with FFT-Based CNNs and Adaptive Floating-Point Quantization

- Citation key: `krupp2026fftcnn`.
- Authors: Krupp, Lukas; Groß, Marco; Graichen, Michael; Ulrich, Kim; Wehn, Norbert.
- Source: [primary text](https://arxiv.org/html/2608.19837v1).
- Reviewed: 2026-12-10. **Focused primary reading**: Sections II–V; arXiv v1, 20 August 2026. No reproduction.

## Mechanism and research boundary

FP8 FFT convolution uses two scaling alternatives: a predetermined per-stage
bias decrement, or scaling the prepared weights by the inverse transform factor.
Layer biases are chosen through Bayesian search on a calibration subset; runtime
configurability is distinct from autonomous current-block range selection.

The published experiment favors weight scaling over the stage schedule and
retains a substantial accuracy gap to FP32. Its conclusion suggests using actual
distributions within the FFT. This is a relevant implementation precedent, not
evidence that live distribution-aware control is already implemented, or that
FFT is preferable to Winograd on modern models. Include conversion, buffering,
transforms and the static weight-scaling control in any comparison.
