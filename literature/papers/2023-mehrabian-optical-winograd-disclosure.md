# Optical convolutional neural network accelerator

- Citation key: `mehrabian2023opticalwinograd`.
- Inventors: Armin Mehrabian; Volker J. Sorger; Tarek El-Ghazawi; Mario Miscuglio.
- Document: US11704550B2,18 July2023; related application published19 May2022.
- Source: [technical disclosure](https://patents.google.com/patent/US11704550B2/en).
- Reviewed: 2026-12-06. Focused description of Figures5–9 and inverse-transform/ADC ordering; no legal assessment or prototype reproduction.

## Mechanism and comparison

The disclosed path includes photonic Winograd transformations, multiplication and balanced detection, followed by an inverse transform before digitization. Line buffers and separately clocked filter preparation support the dataflow. An inverse before ADC is therefore an explicit existing technical mechanism.

This does not validate our integer representation, shared-scale constraints, live activation policy or error budget. Moving a conversion across a linear transform changes quantization/noise placement; fewer conversion events alone do not prove equal precision or energy. Dynamic range, detector/integrator state and conversion rates need separate bounds and measured output comparisons. Generic photonics plus Winograd or delayed digitization is not a sufficient new research claim.
