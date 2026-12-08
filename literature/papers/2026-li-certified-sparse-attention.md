# Certified Sparse Attention via Perturbed Retrieval

- Citation key: `li2026certifiedsparse`.
- Authors: Runguo Li.
- Publication/version: arXiv2610.24991v1,18October2026; preprint.
- Source: [primary text](https://arxiv.org/html/2610.24991v1).
- Reviewed: 2026-12-09. Focused primary reading: Sections3–5 and7, AppendixA.2/A.3/A.7/A.9 andB.1–B.3; no reproduction.

## Mechanism and comparison boundary

Independent exponential perturbations create nested probability-proportional
samples. Simultaneous confidence events support adaptive stopping. Theorems
separately concern unbiased numerator/denominator estimates and normalized-output
error; a ratio of unbiased estimates is not generally unbiased.

The implementation already shares a low-bit scan, candidate union and key reads
across grouped-query heads. Fresh perturbations are required for its conditional
closed-loop guarantees. General joint-query sampling is not an untouched idea.

Candidate generation scans all keys at four bits, refines through eight-bit
and original keys, and retains originals plus indexes. Section4.5 prices the
scan floor and storage overhead; Section7 reports weak or absent speedups for
some settings. CPU decoding is the evaluated scope, not fixed-array prefill or
video generation. Per-call probability bounds do not certify final task quality,
FP8 arithmetic, whole-block scheduling or chip energy. A hardware extension
must account for packing, replay, statistical assumptions and existing sharing.
