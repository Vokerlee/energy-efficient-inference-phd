# When Dynamic Scaling Fails: A Scale–State Feedback Governs Recurrent-State Quantization in Linear-Attention and SSM LLMs

- Citation key: `jiang2026scalestatefeedback`.
- Authors: Yuhang Jiang.
- Publication/version: arXiv:2610.15139v2, 2026-10-20; preprint.
- Source: [primary text](https://arxiv.org/html/2610.15139v2).
- Reviewed: 2026-12-09. Focused primary reading: Sections 6–8 and the persistent-scale/calibration definitions; complete artifact not audited.

## Mechanism and comparison boundary

Investigates feedback between a quantized recurrent state and scales derived
from that state. Its experiments distinguish numerical containment from retained
model function and compare exposure horizons. Persistent scales are calibrated
offline; state-dependent scales are updated online.

Stochastic rounding and exact outlier retention do not universally repair
functional degradation in the examined settings. Precision allocation is also
compared with a simple early-layer baseline. These are useful controls against
claiming a complicated selector effective from reconstruction error alone.
The scoped observations do not prove all online scaling fails or determine
visual-prefill behavior. Reference-scale interventions use unavailable reference
information and cannot be deployed unchanged. Results were not reproduced.
