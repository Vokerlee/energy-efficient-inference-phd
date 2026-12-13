# Fast floating-point filters for robust predicates

- Citation key: `bartels2023filters`.
- Authors: Tinko Bartels, Vissarion Fisikopoulos and Martin Weiser.
- Publication: BIT Numerical Mathematics63, article31,17May2023; DOI10.1007/s10543-023-00975-x.
- Source: [primary journal text](https://link.springer.com/article/10.1007/s10543-023-00975-x); [preprint metadata](https://arxiv.org/abs/2208.00497).
- Reviewed13December2026: introduction, Definition4, Section3.1 error-map interface and Section3.3 zero-filter motivation. Full recursive proofs, code and benchmarks not audited. Some journal invariant equations render as images and were not reconstructed from missing text.

## Existing apparatus and research boundary

Generates static/semi-static floating-point filters for polynomial predicates,
with a precomputed error component, runtime magnitude expression, protected
underflow variant and a single final branch. Definition4 permits uncertainty
rather than an incorrect sign. Section3.3 distinguishes numerical error-bound
failure at exact zero from separately recognizable structural zero cases.

Consequently, compiling a rounded scalar guard and moving invariant error work
into preparation is existing methodology. A tensor-specific contribution must
justify the original source-to-receiver predicate, reference arithmetic,
available metadata and paid fallback. A geometric exact-real sign guarantee
does not automatically establish native GEMM output equivalence, but that
distinction alone does not demonstrate missing general expressiveness.
