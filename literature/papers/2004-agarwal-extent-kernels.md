# Approximating Extent Measures of Points

- Citation key: `agarwal2004extent`.
- Authors: Pankaj K. Agarwal; Sariel Har-Peled; Kasturi R. Varadarajan.
- Journal of the ACM51(4),606–635,2004. DOI:10.1145/1008731.1008736.
- [Author record](https://sarielhp.org/research/papers/01/fitting/),
  [author PDF](https://sarielhp.org/research/papers/01/fitting/fitting.pdf).
- Reviewed12December2026: author manuscript dated9February2003,
  re-LaTeXed28November2017,29PDFpages. Section2 envelope/extent/kernel
  definitions, duality Lemma2.4, and Theorems3.7–3.8 statements/short
  reductions inspected. Detailed construction proofs and applications
  were not audited; no implementation reproduced.

## Existing apparatus and research boundary

The paper formalizes small subsets preserving directional width and
function-family extent. Duality relates affine functions to coefficient
points. The cited theorems already supply dimension-dependent subset-size
and preparation bounds. Preserving a few joint coefficient pairs for
future linear queries is therefore an established geometric tool.

Width is maximum minus minimum; it is not automatically a multiplicative
upper bound on a one-sided receiving maximum. For nonnegative coefficient
pairs and nonnegative query directions, including a zero anchor converts
the target to an extent. A separately justified inflation by
`1/(1-epsilon)` can then turn the retained lower approximation into an
upper bound. This transfer needs explicit assumptions.

Prepared tensor observers additionally require finite-word rounding,
metadata across reduction ranks, source availability and charged query
service. The inspected material does not supply those hardware contracts
or a final neural-quality guarantee. Its geometric machinery should be
used as a prior component rather than renamed as a new observer theory.
