# End-to-End Deployment of Winograd-Based DNNs on Edge GPU

- Citation key: `mori2024edgewinograd`.
- Authors: Pierpaolo Mori; Mohammad Shanur Rahman; Lukas Frickenstein; Shambhavi Balamuthu Sampath; Moritz Thoma; Nael Fasfous; Manoj Rohit Vemparala; Alexander Frickenstein; Walter Stechele; Claudio Passerone.
- Publication: Electronics 13(22), 4538, 2024.
- Source: [publisher full text](https://www.mdpi.com/2079-9292/13/22/4538).
- Reviewed: 2026-12-01. Status: **full-text focused reading**.
- Reading focus: Sections 3.3–3.4 and 4; preparation, integer transformations and evaluation scope.

## Mechanism and comparison

Learns clipping ranges during Winograd-aware training and prepares transformed
weights offline. The batch-one CUDA implementation performs integer input
transformations with 16-bit intermediates, requantizes operands to INT8, and
stores transformed tiles before matrix multiplication. Evaluates task quality
and Jetson Orin Nano latency.

## Limits

Trainable clipping is not autonomous estimation from each current inference
input. Fully integer transforms and edge deployment are nevertheless existing
work. Its transformed-memory traffic and GPU timing do not establish costs
for our on-chip buffers or matrix interface. Compare against its implementation
components without assuming training-free quantization will be more accurate.
