# NITI: Training Integer Neural Networks Using Integer-only Arithmetic

- Citation key: `wang2022niti`.
- Authors: Maolin Wang; Seyedramin Rasoulinezhad; Philip H. W. Leong; Hayden K. H. So.
- Publication/version: IEEE Transactions on Parallel and Distributed Systems (2022), DOI10.1109/TPDS.2022.3149787; arXiv2009.13108v2 (2022-02-11), initially submitted2020.
- Source: [versioned primary manuscript](https://arxiv.org/abs/2009.13108v2).
- Reviewed: 2026-12-02. **Full-text focused reading**, Section3.4/Algorithms2–3 and introductory implementation/results scope.

## Mechanism and relevance

Uses integer storage/arithmetic for training, with range-dependent shifts between INT32 intermediate products and narrow stored values. Pseudo-stochastic rounding compares two portions of discarded fractional bits instead of drawing an external random number. The paper reports integer-GPU training experiments.

This is an established inexpensive rounding alternative and a useful implementation comparator. Dynamic shifts and integer execution are not new by themselves.

## Transfer boundary

The bit-derived choice is deterministic given its input. Near-uniform histograms over changing training values do not establish centered independent rounding conditional on one fixed activation tensor. A probability bound assuming fresh independent noise cannot be transferred unchanged. Training convergence also differs from preserving a pretrained diffusion model's inference output. Hardware savings and accuracy claims were not reproduced; no target-array energy is inferred.
