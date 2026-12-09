# Neural network processing device, neural network processing method, and neural network processing program

- Citation key: `ntt2024clippingwinograd`.
- Applicant: Nippon Telegraph and Telephone Corporation.
- Publication: WO2024224534A1, 31 October 2024; priority 26 April 2023.
- Source: [primary disclosure](https://patents.google.com/patent/WO2024224534A1/en).
- Reviewed: 2026-12-09; translated description around Figure 8 steps S70–S82 and channel/kernel-threshold variants. No circuit or experimental reproduction.

## Mechanism and timing boundary

The arithmetic circuit measures clipping during channel accumulation. Thresholds
choose a larger quantization step or disable Winograd for a subsequent layer.
For video, the disclosure explicitly says already-completed current-frame
adjustments cannot be changed: measured clipping affects later frames. Other
variants use channel count, kernel size or their product; thresholds can be
layer-specific. Separate thresholds apply with and without Winograd.

This is genuine online feedback combined with prepared thresholds, not merely
an offline fixed-precision setting. It directly precedes joint path/quantization
control and predictive use of past clipping. However, lagged clipping does not
certify the current unobserved values or preserve a bit-exact encoded operator.

A current-source, lane-varying exact realization with a shared output decoder
is not instantiated by the inspected Figure 8 mechanism. Neither absence
throughout the disclosure nor novelty follows. Compare feedback delay, rounding,
control preparation and transformed-weight service explicitly. Disclosed
performance and accuracy were not independently verified.
