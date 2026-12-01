# Diffusers caching: fixed text projections and approximate temporal reuse

- Citation key: `huggingface2026diffusioncache`.
- Author: Hugging Face Diffusers contributors.
- Primary sources: [optimization guide](https://huggingface.co/docs/diffusers/main/optimization/cache); [cache API](https://huggingface.co/docs/diffusers/main/en/api/cache).
- Source snapshot: [guide at d9586a3](https://github.com/huggingface/diffusers/blob/d9586a3dc62cce5091bdb7cff981d725f4a6dfe5/docs/source/en/optimization/cache.md), committed 2026-11-17.
- Reviewed: 2026-12-01. Official documentation; not a new experimental paper.

## Relevant existing mechanisms

Text KV Cache computes text key/value projections once and reuses them
through denoising. The documented integration currently targets
NucleusMoE image blocks. PAB, FasterCache and FirstBlockCache instead
approximate varying attention or block computations. MagCache uses
checkpoint/scheduler-specific measured ratios; TaylorSeer predicts later
activations from earlier states.

## Research boundary

Exact reuse of fixed conditioning projections is an established baseline,
not a new algorithm. Approximate feature reuse, quantizing stored values,
and allocating a limited on-chip cache introduce different quality and
cost questions. Guidance branches and generation resets need distinct
cache ownership; reusing the wrong condition is invalid.

The current main documentation describes a newer software state than the
experiments' pinned Diffusers 0.35.2. It neither implies those APIs exist
locally nor establishes support for the tested Wan/SANA models. No cache
implementation or claimed speedup was reproduced by this review.
