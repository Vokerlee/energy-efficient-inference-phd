# Dynamic quantization for deep neural network inference system and method

- Citation key: `desappan2021dynamicquantization`.
- Inventors: Kumar Desappan; Manu Mathew; Pramod Kumar Swami; Praveen Eppa.
- Texas Instruments patent application US20210150248A1, published20May2021;
  priority6July2017. This review concerns the technical disclosure, not legal scope.
- [Primary disclosure](https://patents.google.com/patent/US20210150248A1/en).
- Reviewed13December2026: description accompanying Figures6–8, especially
  predicted/current extrema, Figure7A initialization and range updating.
  Image-only pseudocode, complete claims and patent-family differences not audited.

## Existing causal range prediction

The disclosure uses predicted extrema to quantize before complete current
feature-map extrema are available. Current statistics update later predictions;
exponential or weighted averaging is expressly described. Initialization can
use a full current-range pass. Avoiding wide accumulator write/read traffic
through early range selection is therefore explicit prior art.

Historical prediction is a different contract from guaranteeing the exact
quantizer selected by the completed current group. The latter requires an
appropriate retained state, correction or replay when ranges change. Predicted
ranges, moving averages and reduced retention alone are insufficient novelty.
The disclosure's accuracy, access and power claims were not reproduced and
are not a target-chip energy model.
