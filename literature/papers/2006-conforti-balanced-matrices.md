# Balanced matrices

- Citation key: `conforti2006balanced`.
- Authors: Michele Conforti; Gérard Cornuéjols; Kristina Vušković.
- Publication: Discrete Mathematics 306(19–20), 2411–2437, 2006; DOI 10.1016/j.disc.2005.12.033.
- Primary: [author manuscript](https://eprints.whiterose.ac.uk/id/eprint/74351/2/surveyFINAL.pdf); [published metadata](https://www.sciencedirect.com/science/article/pii/S0012365X06003293).
- Reviewed: 14 December 2026. Focused Introduction, Section 2 definitions/Theorem 2.1 statement and Section 4.2 opening definitions/Theorem 4.4 statement. Subsequent proofs, recognition algorithms and computations were not independently audited.

## Relevant established apparatus

For binary matrices, balancedness excludes odd square submatrices with exactly
two ones in each row and column. Theorem 2.1, attributed to earlier work by
Berge and Fulkerson–Hoffman–Oppenheim, characterizes balancedness through
integrality of packing, covering and partitioning polytopes for **every**
submatrix. Integrality of one chosen instance is a weaker assertion.

Section 4.2 calls a binary matrix **perfect** when its packing polytope is
integral. Theorem 4.4 relates this property to the maximal-support rows being
the clique-node matrix of a perfect graph. This is an existing structural
characterization; balancedness is sufficient rather than necessary for
integrality of one full packing polytope.

This gives an existing sufficient condition for simplifying fractional
encoders in a **fixed binary dictionary**. It does not choose that dictionary,
replace arbitrary real generators, or establish native rounding, transition
work or hardware cost. The matrix of permitted source patterns and the matrix
of stored generators are separate objects; balancedness of either must be
checked on the intended object. Fractional rectangle-weight objectives are
also distinct from counting nonzero updates.

The repository PDF cover sheet mislabels the journal as Discrete Applied
Mathematics; the publisher identifies Discrete Mathematics. The bibliography
uses the publisher's journal, volume and pages.
