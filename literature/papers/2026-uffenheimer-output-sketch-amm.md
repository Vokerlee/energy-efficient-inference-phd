# Improved Sparse Recovery for Approximate Matrix Multiplication

- Citation key: uffenheimer2026outputsketch.
- Authors: Yahel Uffenheimer; Omri Weinstein.
- Version: arXiv:2602.04386v1, submitted 4 February 2026; PDF dated 5 February.
- Sources: [primary HTML](https://arxiv.org/html/2602.04386v1), [PDF](https://arxiv.org/pdf/2602.04386v1).
- Reviewed: 2026-12-11, focused Sections 2.1–2.4, Algorithm 1, Propositions 2.4–2.5, Remarks 2.6–2.7 and Section 3; no reproduction.

## Mechanism and comparison boundary

Two-sided signed Hadamard transforms permit computing selected entries of the
transformed product, then decoding. Runtime is O(n²(r+log n)) for square,
power-of-two dimensions. The biased estimator's expected Frobenius squared
error is (1−r/n)||AB||²; rescaling gives an unbiased alternative.

Output-relative approximation is therefore existing theory. It is not a cheap
output-norm observer or a finite fixed-array implementation. Keep bias,
variance, per-coordinate MSE and high-probability quality distinct. Selection
layout, transforms, native issue utilization and decoding remain paid.
Small expected tensor error and final network quality are separate contracts.
