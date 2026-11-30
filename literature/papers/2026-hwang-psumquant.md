# PsumQuant: In-line Post-training Partial Sum Quantizer for Energy Efficient NPU Inference

- Citation key: `hwang2026psumquant`.
- Authors: Sangwoo Hwang; Yeeun Hong; Jaeha Kung.
- Publication: ICML 2026, PMLR 306:48965–48977.
- Source: [proceedings](https://proceedings.mlr.press/v306/hwang26a.html); [full paper](https://raw.githubusercontent.com/mlresearch/v306/main/assets/hwang26a/hwang26a.pdf).
- Reviewed: 2026-11-30. Status: **full-text focused reading**.
- Reading focus: §§3–4.3, experimental setup and global-buffer accumulation.

## Mechanism and relevance

A calibrated vector predicts each current partial-sum scale as
`S = abs(a dot v) + b`. Parameters are shared over sequence positions and
prepared through layer-local PTQ; scale values change with live inputs.
This is runtime adaptation with offline preparation. Activation crest factors
weight calibration; they should not be assumed to require a live crest observer.

The projection uses an additional PE column. The max-based comparison instead
requires a pipelined reduction and raw-output delay storage. Counting only
comparators misses this buffering cost. Quantized output partials are aligned
and accumulated in a wider global-buffer representation; 8-bit output encoding
does not imply every accumulation state is 8-bit.

## Comparison boundary

Live partial-sum prediction and output compression are established baselines.
Evaluation combines numerical emulation, 65nm synthesis and modeled energy;
reported savings are not measurements of our architecture. Predictor coefficient
formats and timing need implementation verification before reuse. Our output
cadence, retention and packing constraints must be priced separately.
