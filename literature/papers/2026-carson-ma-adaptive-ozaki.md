# Adaptive accuracy-driven splitting in Ozaki matrix multiplication and application to block LU factorization

- Citation key: `carson2026adaptiveozaki`.
- Authors: Erin Carson; Yuxin Ma.
- Publication: arXiv2611.03158v1, 2 November2026.
- Source: [primary text](https://arxiv.org/html/2611.03158v1).
- Reviewed: 2026-12-06. Focused reading: Sections2.2, 3.1–3.3, 4.1.2; Algorithms2/4 and Table1.

## Mechanism and comparison

Low-precision split products approximate higher-precision multiplication. Explicit truncation/accumulation bounds select split counts for prescribed accuracy. Cheaper lower estimates avoid a full absolute-value product; zero estimates are inconclusive. An adaptive LU strategy updates prefix norms.

Accuracy-driven splitting and cheap, application-aware error control are established. The normwise reference uses input-row and weight-column norms, not a potentially cancelling actual output. The floating-point scheme does not directly price INT8 digits, Winograd inverses, photonic setup or residual storage. Hardware adaptation can contribute; the underlying numerical principle is already known.
