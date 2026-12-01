# Dynamic Network Quantization for Efficient Video Inference

- Citation key: `sun2021dynamicvideoquant`.
- Authors: Ximeng Sun; Rameswar Panda; Chun-Fu Chen; Aude Oliva; Rogerio Feris; Kate Saenko.
- Source: [primary text](https://arxiv.org/abs/2108.10394v1).
- Reviewed:2026-12-01. ICCV2021 camera-ready arXiv2108.10394v1. Abstract-only review; full policy implementation not inspected.

## Mechanism and comparison boundary

Learns a lightweight policy network jointly with a video recognizer to
choose frame-dependent precision. Dynamic content-dependent video precision
is established prior art. The trained controller, recognition task and
policy overhead distinguish it from a scalar hardware selector for unchanged
generative convolutions. Full-text study and implementation-level cost
comparison remain outstanding; the abstract does not establish a particular
systolic-memory mapping or our error contract.
