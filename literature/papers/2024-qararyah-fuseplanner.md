# Fusing Depthwise and Pointwise Convolutions for Efficient Inference on GPUs

- Citation key: `qararyah2024fuseplanner`.
- Authors: Fareed Qararyah; Muhammad Waqar Azhar; Mohammad Ali Maleki; Pedro Trancoso.
- Publication: archived 2024 author paper, pp. 58–67.
- Source: [institutional full text](https://research.chalmers.se/publication/543131/file/543131_Fulltext.pdf), [institutional record](https://research.chalmers.se/publication/543131).
- Reviewed: 2026-12-09. **Focused full-text reading**: FCM structure, Sections 4.1–4.2 and evaluation setup; implementations/results not reproduced.

## Mechanism and comparison boundary

Fused Convolutional Modules communicate intermediate values locally.
FusePlanner compares their modeled memory accesses with separate kernels,
including overlap, communication buffers and recomputation/reloads induced
by joint tiling. Precision affects which fusion choices fit.

The models assume aligned/coalesced accesses and a specified stationary
dataflow; fitting tiles is not a proof of arbitrary bank service. Generic
fusion selection and precision-dependent capacity are existing comparators,
not an autonomous per-input quantization policy. GPU measurements do not
determine another accelerator's energy.

Identifier caution: the archived cover and article body show different ACM
DOIs. DOI links could not be verified in this reading; the title and primary
archive identify the inspected artifact. Do not silently combine both records.
