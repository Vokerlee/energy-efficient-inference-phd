# HMQ: Hardware Friendly Mixed Precision Quantization Block for CNNs

- Citation key: `habi2020hmq`.
- Authors: Hai Victor Habi; Roy H. Jennings; Arnon Netzer.
- Source: [2020 primary text](https://arxiv.org/html/2007.09952v1).
- Reading: primary §§3–4, especially §4.2, on2026-12-07; unreproduced.

## Mechanism and comparison boundary

HMQ trains uniform quantizers using SGD and a Gumbel-Softmax search over threshold/bit-width pairs. Thresholds are constrained to powers of two. Inference freezes the selected pair. Activation threshold candidates use maxima over the entire training set; a memory cap determines each activation tensor's bit width in the presented compression scheme.

This establishes power-of-two threshold search and explicit activation-memory constraints as prior art. It does not establish a calibration-free choice from each arriving source row or the cost of a banked integer Winograd frontend. Compare preparation, scale granularity and actual retained intermediates; a hardware-friendly quantizer is not evidence that conversion or buffering is free.
