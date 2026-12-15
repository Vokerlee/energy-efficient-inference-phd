# In-Hindsight Quantization Range Estimation for Quantized Training

- Marios Fournarakis; Markus Nagel. arXiv:2105.04246v1, 2021.
- [Primary text](https://arxiv.org/html/2105.04246v1).
- Read 15 December 2026: Sections 3.2, 4–4.1 and 6, equations 1–5,
  Figures 2–4; Section 5.2 setup for the initialization premise. Training
  experiments and code were not reproduced.

## Mechanism and useful boundary

Previous ranges quantize the current tensor; accumulator min/max statistics
update an exponential moving average for the next iteration. The training
setup includes initial activation-range calibration.

The traffic comparison charges full accumulator-output spill and reread.
This schedule is not a universal lower bound for buffered or fused execution,
nor a device-energy measurement.

Treat this as a lagged prediction baseline. A deterministic current-input
certificate additionally needs paid checks, source retention and recovery;
its inference guarantee does not follow from these training results.
