# CoDR: Computation and Data Reuse Aware CNN Accelerator

- Citation key: `khadem2021codr`.
- Authors: Alireza Khadem; Haojie Ye; Trevor Mudge.
- Version: arXiv2104.09798v1, 20 April 2021.
- Source: [primary full text](https://arxiv.org/html/2104.09798v1).
- Reviewed: 2026-12-07. **Full-text focused reading**, SectionsII–III. Results not reproduced.

## Mechanism and comparison boundary

Combines zero skipping, repeated-weight sharing and differential computation
in a scalar-matrix convolution dataflow. Customized run-length streams encode
unique weight differences, repetition counts and output indices. Compression
parameters are selected per structure/layer; this is distinct from selecting
activation precision from current values.

Loop ordering keeps inputs and outputs stationary because their accesses can
cost more than compressed weight accesses. Thus fewer arithmetic operations
alone are an incomplete optimization objective: metadata, reconstruction and
which operand actually moves matter.

This is prior art for combining complementary reuse mechanisms and optimizing
their memory mapping jointly. It supplies a useful comparison framework, not
proof that the same benefit transfers to modern generative decoders or a
fixed-width systolic interface. Static weight preparation and live hardware
decoding should be distinguished from online activation statistics.
