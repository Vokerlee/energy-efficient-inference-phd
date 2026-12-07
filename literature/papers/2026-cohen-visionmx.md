# VisionMX: Unlocking Microscaling Post-Training Quantization for Vision Models

- Citation key: `cohen2026visionmx`.
- Authors: Elad Dror Cohen; Ofir Gordon; Lior Dikstein; Idan Achituve; Hai Victor Habi.
- Source: [primary record](https://arxiv.org/abs/2610.03218v1).
- Reviewed2026-12-07: **current primary abstract and metadata; full method/evaluation pending**. No code/results reproduced.

## Mechanism, relevance and limits

The abstract identifies block-scale representation, convolutional weight/codebook alignment and underuse of signed codes by nonnegative activations as different failure sources. VisionMX combines bounded weight rounding with a foldable activation affine correction and evaluates several vision tasks.

This is relevant to range asymmetry and to separating representation error from range estimation. Affine corrections and vision-specific MX adaptation already have precedent; a generic shift alone is not a new controller. Preparation, live scale selection, spatial padding and correction placement require full-method reading before comparison with a calibration-free hardware path. The abstract does not establish source-cache capacity, matrix-array service or target energy. No algorithm or result was reproduced.
