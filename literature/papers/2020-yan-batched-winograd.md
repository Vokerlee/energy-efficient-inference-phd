# Optimizing Batched Winograd Convolution on GPUs

- Citation key: `yan2020batchedwinograd`.
- Authors: Da Yan; Wei Wang; Xiaowen Chu.
- Publication: PPoPP 2020; DOI:10.1145/3332466.3374520.
- Primary source: [author-hosted paper](https://www.cse.ust.hk/~weiwa/papers/yan-ppopp20.pdf).
- Reviewed: 2026-12-01. Focus: motivation and Section 3, including implicit zero padding.

## Contribution and relevance

The paper optimizes FP32 Winograd on Volta/Turing through workload/layout
changes, blocking, software pipelining and native instruction scheduling.
It treats memory coalescing, shared-memory bank conflicts and register
pressure as limits to exploiting reduced multiplication count.

Its implicit-padding implementation masks loads and packs predicate state
to avoid register spilling. Thus omitting geometric zeros is a required
strong baseline for producer-source compression, not activation sparsity
or a new compression opportunity. Padding predicates and address handling
still consume resources.

## Comparison boundary

The implementation targets particular GPU generations and FP32 arithmetic.
Its measured speedups are not predictions for a fixed K/N systolic array,
an integer source codec or the proposed memory subsystem. Reuse its
measurement discipline and explicit layout/overhead analysis, while
separately testing actual modified network quality. No reported GPU
results were reproduced here.
