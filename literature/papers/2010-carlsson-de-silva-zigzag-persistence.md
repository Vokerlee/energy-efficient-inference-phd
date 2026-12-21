# Zigzag Persistence

- Citation key: `carlsson2010zigzag`.
- Authors: Gunnar Carlsson and Vin de Silva.
- Publication: Foundations of Computational Mathematics, 10, 367–405, 2010. DOI 10.1007/s10208-010-9066-0.
- Sources: [author manuscript](https://arxiv.org/abs/0812.0197) and [publisher record](https://link.springer.com/article/10.1007/s10208-010-9066-0).
- Scope checked: Theorem 2.5 and Sections 4.1–4.3 of the author manuscript.

## Relevance and boundary

The paper uses Gabriel's theorem to decompose a finite chain
of vector spaces and directed linear maps into one-dimensional
interval summands. It also gives procedures to obtain a
decomposition. The result applies to chains alternating
between state row spaces and their adjacent intersections.
The [storage application](../../research/program/COMPOSITION.md#simultaneous-bases-and-a-write-port-test)
uses those summands to keep coordinates in place and minimize
logical rewrites for prescribed states. Operand production,
bank assignment, vector arithmetic and deadlines are separate
physical constraints.
