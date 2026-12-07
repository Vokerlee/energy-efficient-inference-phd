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

## Pinned implementation refresh — 2026-12-07

Inspected `qflash/kernel.py` and `qflash/attention.py` at
[`cff49be5221a6870daf6a6d28dad8df8de38fe24`](https://github.com/EfficientCompLab/qflash/tree/cff49be5221a6870daf6a6d28dad8df8de38fe24),
and the kernel at submitted tag
[`ijcai26`,46adca5a179f7a52ab70119916fe09870121be86](https://github.com/EfficientCompLab/qflash/blob/46adca5a179f7a52ab70119916fe09870121be86/qflash/kernel.py).
Code inspection only; no GPU/accuracy/energy reproduction.

The wrapper recomputes Q/K/V absmax scales each call, quantizes in floating
point, and forms scalar fixed-point softmax parameters. Its current integer
kernel uses a leading-zero/Newton reciprocal and multiply-high for final
normalization; the submitted tag instead has accumulator/denominator division
followed by conversion to INT32. Do not assume identical compiled arithmetic
across these revisions; no assembly was inspected.

`return_mode='latency'` benchmarks the kernel callable after scale observation,
quantization and optional mask preparation. Output rescaling also occurs outside
that callable. This source timing path is not a measurement of complete dynamic
quantization cost or evidence about every timing reported in the paper.

The [FPGA QFlash by Lou et al.](2026-lou-qflash-fpga.md) is a separate project:
prepared quantization parameters and live online-softmax state have different
roles there. Tensor-wide Q/K scaling here is an implementation choice, not a
proof that row-specific Q with compatible K scales is mathematically impossible.
