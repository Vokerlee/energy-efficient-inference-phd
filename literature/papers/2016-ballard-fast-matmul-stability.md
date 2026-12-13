# Improving the Numerical Stability of Fast Matrix Multiplication

- Citation key: `ballard2016stability`.
- Publication: SIMAX37(4),1382–1418,2016; DOI10.1137/15M1032168; inspected arXivv2.
- Source: [primary text](https://arxiv.org/pdf/1507.00687v2).
- Focused review,13December2026: Introduction, Section3,4.1–4.3/Definitions1–2 and Theorem3 statement; full proof, scaling methods and experiments not reproduced.

## Existing mechanism and comparison boundary

Separates arithmetic accumulation and coefficient-growth factors of fast
bilinear algorithms. It distinguishes classical componentwise guarantees from
normwise bounds affected by contributions that eventually cancel. Algorithm
representation and input scaling are already explicit numerical design axes.

This is direct prior for analyzing a sparse signed response basis. Counting
fewer operations or retained vectors does not establish a stable result. Its
recursive matrix-product analysis is not an implemented error certificate for
our rescaling circuit, and neither its first-order bounds nor its benchmarks
supply custom-chip arithmetic or energy guarantees.
