# Online Temporal Rotations for 2 Bit KV-Cache Quantization in Video Diffusion Transformers

- Citation key: `lucas2026trq`.
- Authors: Lucas, Ryan and Prastakos, Petros and Mazumder, Rahul.
- Source: [primary text](https://arxiv.org/html/2611.26334v1).
- Reviewed:2026-12-01. Focused full-text reading,Sections4.2–4.4; no reproduction.

## Contribution and comparison boundary

Fits channel rotations from temporally adjacent video-cache blocks using a
tree of discrete planar rotations and a fixed Hadamard transform. Application
uses adds, swaps and scalar scaling rather than a dense transform matrix.
Angles adapt online; Section4.4 nevertheless selects tree layouts offline
using eight calibration videos. It is not wholly calibration-free.

Cheap fitted channel transforms and runtime cache adaptation are existing
ideas. Include forward/inverse transforms, metadata, receiver compatibility
and buffering. The fixed-tree optimality result addresses its stated mean
objective, not arbitrary task quality or systolic energy. It does not prove
that compressed source values preserve arbitrary subsequent linear transforms.
