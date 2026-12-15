# A Deterministic Single Exponential Time Algorithm for Most Lattice Problems Based on Voronoi Cell Computations

- Citation key: `micciancio2013voronoi`.
- Daniele Micciancio; Panagiotis Voulgaris. SIAM Journal on Computing
  42(3),1364--1391,2013. DOI: `10.1137/100811970`.
- [Publisher record](https://epubs.siam.org/doi/10.1137/100811970),
  [full preprint, ECCC2010/014 revision1](https://eccc.weizmann.ac.il/report/2010/014/revision/1/download/).
- Reviewed15December2026: preprint Section1.1 and Section3,
  Observation3.1 proof and Theorem3.2 statement. Later algorithm proofs and
  implementations were not audited or reproduced.

## Established apparatus and comparison boundary

The closest-vector problem can be expressed through a shortest element
of a translated lattice and membership in its closed Voronoi cell.
The classical relevant-vector criterion uses shortest vectors in parity
cosets. Preprocessing a lattice for later target queries is also established;
its preparation and storage must be included in any runtime comparison.

This supplies a direct comparator for receiver-weighted rounding.
A comparison between a fine reconstruction and a coarse lattice becomes
ordinary nearest-point membership only when that reconstruction belongs
to the coarse lattice. Otherwise its error radius must be compared with
the coarse nearest-point distance. Rank, discreteness, feasible code sets
and basis transformations require explicit translation.

No cheap tensor observer, native matrix-array mapping or energy result
follows from the general lattice algorithm. Finite-source ordering claims
require their own proof and priority comparison.
