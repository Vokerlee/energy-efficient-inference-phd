# MixQ: Taming Dynamic Outliers in Mixed-Precision Quantization by Online Prediction

- Citation key: `chen2024mixq`.
- Authors: Chen, Yidong; Zhang, Chen; Dong, Rongchao; Zhang, Haoyuan; Zhang, Yonghua; Lu, Zhonghua; Zhai, Jidong.
- Publication: SC, 2024.
- Source: [paper](https://pacman.cs.tsinghua.edu.cn/~zjd/publication/generated/dblp-confsc-00030-dzzlz-24/).
- Refreshed: 2026-12-07. Status: **official conference abstract read; full-text review pending**.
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
