# Hypergraph-Based Source Codes for Function Computation Under Maximal Distortion

- Citation key: `basu2022hypergraph`.
- Authors: Sourya Basu; Daewon Seo; Lav R. Varshney.
- Publication: IEEE Journal on Selected Areas in Information Theory 3(4), 824–838, 2022; DOI 10.1109/JSAIT.2022.3232222.
- Source: [version 2 primary text](https://arxiv.org/pdf/2204.02586v2).
- Reviewed: 2026-12-12. Focused Section II-A, II-B Definitions 1–4, III-B Theorem 2 formulation and decoder argument, III-D, and Section V-A successive-refinement statement/Corollary 3; full proofs and code performance not audited.

## Established apparatus and comparison boundary

Hyperedges contain inputs whose function values fit a common tolerance ball
for each supported side-information value. Maximal hyperedges can overlap;
they need not define a partition. This already formalizes joint compatibility
of approximate reconstructions. The paper extends the approach to several
coding settings, including successive refinement.

The asymptotic criterion makes the expected fraction of tolerance violations
vanish; it is not a finite-word guarantee for every execution. A
rate-distortion region also does not determine recovery transactions, observer
arithmetic or service deadlines. Those require a separate operational model.
The inspected journal text incorporates earlier DCC and ISIT 2020 work; the
separate ISIT proceedings text was not inspected here.
