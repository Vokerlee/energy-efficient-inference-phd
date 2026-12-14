# Finding a Closest Point in a Lattice of Voronoi's First Kind

- Citation key: `mckilliam2014firstkind`.
- Robby G. McKilliam; Alex Grant; I. Vaughan L. Clarkson.
- SIAM Journal on Discrete Mathematics 28(3), 1405–1422, 2014.
  DOI: `10.1137/140952806`.
- [Published author-hosted PDF](https://staff.itee.uq.edu.au/vaughan/Publications/first-kind.pdf),
  [publisher record](https://epubs.siam.org/doi/10.1137/140952806).
- Reviewed 15 December 2026: Abstract/Introduction, Section 2's Voronoi
  definitions, Section 4's obtuse-superbasis definition and Theorem 4.1
  statement, and the Section 7 construction/preparation caveat. Algorithm
  proofs, minimum-cut implementation and experiments were not audited.

## Relevant established geometry

Given an obtuse superbasis, the method finds a closest lattice point using
relevant-vector steps and minimum cuts. The paper already supplies structured
closest-point geometry, not merely a generic exhaustive search. Its stated
operation bound excludes discovering a suitable superbasis from an arbitrary
input basis. The inspected construction uses nonpositive off-diagonal
parameters and diagonal sums to obtain a positive-semidefinite Gram matrix.

This is a required comparator for receiver-weighted rounding and parity
arguments. A finite-source precision-order characterization differs from
decoding one target, but that distinction alone establishes no novelty.
Rank-deficient receiving maps, arbitrary real versus rational weights,
coordinate-wise feasible code sets and basis changes require explicit
translation before importing a lattice algorithm. No native tensor cost,
runtime observer or neural accuracy result was reproduced.
