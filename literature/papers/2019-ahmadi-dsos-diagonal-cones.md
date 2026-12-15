# DSOS and SDSOS Optimization: More Tractable Alternatives to Sum of Squares and Semidefinite Optimization

- Citation key: `ahmadi2019dsos`.
- Amir Ali Ahmadi; Anirudha Majumdar. SIAM Journal on Applied Algebra and
  Geometry 3(2):193–230, 2019; DOI `10.1137/18M118935X`.
- Primary sources: [publisher](https://epubs.siam.org/doi/10.1137/18M118935X),
  [author manuscript](https://optimization-online.org/wp-content/uploads/2017/06/6067.pdf).
- Focused reading, 15 December 2026: Definition 3.3, Lemma 3.5 and nearby
  diagonal-cone/dual discussion. Later hierarchies, proofs and experiments
  not audited or reproduced. The manuscript attributes Lemma 3.5 to
  Barker and Carlson (1975). Their original Theorem 2 now has a separate
  [focused review](1975-barker-carlson-diagonal-cones.md); this does not
  upgrade the scope of the rest of the present manuscript review.

## Existing apparatus and comparison boundary

Uses diagonal and scaled diagonal dominance as tractable matrix cones.
The recalled generator characterization of symmetric diagonally dominant
matrices gives their dual through elementary one- and two-coordinate
quadratic tests. Diagonal-cone duality and LP/SOCP representations are
therefore existing tools, not new precision-analysis machinery.

A proposed finite-rounding comparison can map to a linearly transformed
version of this established cone. Its possible contribution would be an
exact numerical-source realizability result and useful consequences, not
a new cone or generic optimization method. Diagonal entry scaling in that
algebraic map differs from choosing a physical activation quantizer scale;
none of this supplies free hardware Gram preparation or runtime benefit.
