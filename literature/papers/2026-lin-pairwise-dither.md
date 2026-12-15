# Pairwise-Independent Dithering for Single-Stage Hadamard Quantization

- Citation key: `lin2026pairwisedither`.
- Authors: Honghao Lin; Vahab Mirrokni; David P. Woodruff.
- Version: arXiv:2608.02564v1, 3 August 2026; preprint.
- Source: [primary manuscript](https://arxiv.org/html/2608.02564v1).
- Reviewed: 2026-12-15. **Focused primary reading:** introduction, main-theorem statement, Section 3/Lemma 3.1, Algorithm 1 and Propositions 3.2–3.3 with displayed proofs. Later proof sections and implementations were not audited.

## Mechanism and boundary

Two continuous uniform seeds generate pairwise-independent modulo-one dithers. Conditional centering removes cross terms in a fixed-query second moment. Pairwise randomness for receiving-error analysis is therefore prior. The shared randomness is excluded from payload accounting.

A finite-word implementation must establish its own joint distribution, scalar rounding law and cost. This review does not identify a defect in the continuous proof or establish a native accelerator implementation. No experiment was reproduced.
