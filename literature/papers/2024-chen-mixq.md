# MixQ: Taming Dynamic Outliers in Mixed-Precision Quantization by Online Prediction

- Citation key: `chen2024mixq`.
- Authors: Chen, Yidong; Zhang, Chen; Dong, Rongchao; Zhang, Haoyuan; Zhang, Yonghua; Lu, Zhonghua; Zhai, Jidong.
- Publication: SC, 2024.
- Source: [paper](https://pacman.cs.tsinghua.edu.cn/~zjd/publication/generated/dblp-confsc-00030-dzzlz-24/).
- Refreshed: 2026-12-07. Status: **official abstract and selected pinned wrappers read; full-text review pending**.
- Evidence: [SC24 abstract](https://sc24.supercomputing.org/proceedings/tech_paper/tech_paper_pages/pap194.html), author record and project documentation.
- DOI: [10.1109/SC41406.2024.00080](https://doi.org/10.1109/SC41406.2024.00080).

## What it establishes

The abstract describes locality-based online outlier prediction, quantization
ahead of detection (QAD) that verifies predictions, and a dedicated structure
for sparse outlier processing. It reports predicting every outlier for95.8%
of tokens in its evaluated setting. This is a reported statistic, not our
reproduction or a guarantee for other inputs.

## Relevance to our goals

A mandatory competitor for speculative quantization and checked outlier/range
prediction. Prediction before detection and sparse higher-precision handling
cannot be claimed as new merely by applying those general ideas online.

## Limits and transfer conditions

The abstract does not establish exact predictor state, fallback/replay cost,
original-value retention, SRAM port requirements or applicability to Winograd
activations. Review the full algorithm before claiming a distinction in those
details. The reported GPU LLM acceleration is not target accelerator energy.
Code and results have not been reproduced.

## Selected implementation reading

Read `MixLinear_GEMM` in
[`linear.py` at03e7c5cc](https://github.com/Qcompiler/MIXQ/blob/03e7c5cc663b5a698c21cd9a3aef06df498d55b7/mixquant/modules/linear.py)
and [`Cache.py`](https://github.com/Qcompiler/MIXQ/blob/03e7c5cc663b5a698c21cd9a3aef06df498d55b7/mixquant/Cache.py).
The selected forward path checks row-scale overflow against a threshold,
extracts newly found outlier channels, extends index/weight caches and reruns
row quantization. It combines a low-precision product with an FP16 outlier
product. These correction products are part of the inference algorithm,
not extra matrix products used merely to select a mode.

`add_outliers` is disabled when its counter reaches `cache.stop` or the retained
index count exceeds128; the cache default is `stop=2`. This is a concrete
state-lifetime detail in this wrapper, not proof that all configurations,
callers, custom kernels or the published method stop detecting after two calls.
Fused paths receive quantized/cache state from other code; that producer has
not been traced here. Do not equate this selected reading with full QAD review.

The default cache also allocates a large zero tensor. That GPU workspace is
not a demonstrated minimum hardware-state requirement. Preserve the difference
between actual reference allocations and a necessary accelerator contract.

SHA256: `linear.py`31eff4525e5f8d1d5f258dab0bcbf42c2bf3810062d9bf07e0f396f9435a9aba;
`Cache.py`1cae5d404d7567f73e4f81bfbf1e559276140cabbc71dcafd0fc8721f9c1fa5a.
No kernels were installed, executed or inspected in this reading.
