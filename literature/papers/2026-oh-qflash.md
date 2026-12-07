# QFlash: Bridging Quantization and Memory Efficiency in Vision Transformer Attention

- Citation key: `oh2026qflash`.
- Authors: Sehyeon Oh; Yongin Kwon; Jemin Lee.
- Publication: IJCAI2026,1496–1504.
- Sources: [paper](https://ijcai.org/proceedings/2026/0167.pdf); [appendix](https://arxiv.org/html/2604.25306v1).
- Reading: focused §§3–5.3,Algorithm1,AppendixB.1–B.3,2026-12-07; unreproduced.

## Mechanism and comparison boundary

Fused Triton attention uses INT8 products, INT32 accumulation and approximate
integer softmax. Section5.3 explicitly computes activation scales during
inference: genuine dynamic scaling. Other network layers remain floating point.

ScaleRelease removes exponential scaling at each tiled accumulator update;
fixed-point multiplication/shifts avoid expensive GPU division. Shared scales
permit direct integer comparisons.

Use as a live-scale/placement comparator. Fixed8-bit precision, tensor-wide
range barriers and GPU execution differ from current-window hardware control.
Energy evaluation covers one attention workload. Scale reconciliation can
support richer granularities at additional cost; the stated per-token
restriction is not a universal impossibility proof.
