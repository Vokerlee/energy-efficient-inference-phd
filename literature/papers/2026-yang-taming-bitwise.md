# Taming Bitwise Behavior in GPU Kernels with Tensor Core

- Citation key: `yang2026tamingbitwise`.
- Authors: Ziteng Yang; Nicholas J. Riasanovsky; Warren Deng; Vivek Sarkar.
- Version: arXiv:2609.11356v1, 10 September 2026.
- Sources: [record](https://arxiv.org/abs/2609.11356v1); [primary text](https://arxiv.org/html/2609.11356v1).
- Reviewed: 2026-12-09; focused primary Sections 3.2, 4, 6, 7.2 and 8. Implementation not reproduced.

## Mechanism and assumptions

GEMMDesc records reduction grouping, partial/merge types and instruction
semantics. Profiling and cancellation probes reconstruct descriptors; a
finite architecture profile maps library dispatch answers to descriptors.
Static PTX/AMDGCN signatures partition compiled kernels for tuning within
bitwise-equivalent classes.

These are strong existing comparators for reconstruction and arithmetic-aware
autotuning. Reported bit matches are empirical corpus results; the abstract's
complete-match statement excludes a separately identified library tail bug.
Section 8 distinguishes assembly-level reasoning from the machine code
emitted below it and leaves system composition for further work.

## Relevance and comparison scope

The inspected dispatch model depends on architecture and tensor shape. It does
not instantiate identification of a history-dependent quantization controller.
That narrower task still needs its own consequential obstacle and comparison
with system-identification methods. Shape specialization or adding a new
backend alone does not establish a new research contribution.
