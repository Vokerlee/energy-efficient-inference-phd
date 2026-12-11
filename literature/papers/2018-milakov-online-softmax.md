# Online normalizer calculation for softmax

- Citation key: `milakov2018onlinesoftmax`.
- Authors: Maxim Milakov; Natalia Gimelshein.
- Version: arXiv:1805.02867v2, 28 July 2018.
- Source: [primary PDF](https://arxiv.org/pdf/1805.02867v2).
- Reviewed: 2026-12-11. Focused reading: Sections 2–4, Algorithm 3, Theorem 1 and parallel merge Equation 4; benchmarks not reproduced.

## Mechanism and comparison boundary

Carries a running maximum and a rescaled exponential sum, combining the
maximum and denominator scans. Parallel partial states can be merged;
fusion with TopK avoids materializing every probability.

Compact softmax normalization state and rescaling are established techniques.
A proposed sparse score correction must compare against fusion into this
ordinary computation, including state availability and finite arithmetic.
This paper does not supply an activation-precision selector or guarantee
that correcting an estimated score bias improves neural output error.
