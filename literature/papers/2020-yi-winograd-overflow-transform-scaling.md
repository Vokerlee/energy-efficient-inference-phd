# Convolutional neural network processing method and apparatus, device, and storage medium

- Citation key: `yi2020winogradoverflow`.
- Applicant: Guangzhou Baiguoyuan Information Technology Co., Ltd.; inventors 易松松 and 熊祎.
- Publication: WO2020135093A1, 2 July 2020; priority 28 December 2018.
- Source: [primary disclosure](https://patents.google.com/patent/WO2020135093A1/en).
- Reviewed: 2026-12-09; translated description, Figure 2 steps 2030–2100 and the overflow example. Equations rendered as images were not independently transcribed.

## Mechanism and limits

The disclosure quantizes activations before Winograd transformation, while
transforming weights before their quantization. It explicitly checks whether
transforming the quantized input would overflow. If so, it rescales a row of
the input transform and inversely rescales the corresponding weight transform;
otherwise both remain unchanged. The example addresses overflow of `b+c`.

Current-input overflow checks, pre-transform activation quantization and coupled
input/weight transform adjustment are therefore existing disclosed mechanisms.
Do not classify this as exclusively offline preparation. Rounding and the
changed transformed-weight range still require accounting; reciprocal algebraic
scales alone do not prove identity to a finite encoded direct reference.

The inspected steps do not instantiate lane-varying selection among exact
five-product realizations sharing an output decoder. That is a specific
comparison boundary, not a conclusion that the whole disclosure lacks it or
that such selection is novel. No throughput, energy or accuracy was reproduced.
