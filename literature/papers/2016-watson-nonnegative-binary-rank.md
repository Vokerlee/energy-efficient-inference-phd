# Nonnegative Rank vs. Binary Rank

- Citation key: `watson2016nonnegativebinary`.
- Author: Thomas Watson.
- Publication: Chicago Journal of Theoretical Computer Science2016,Article2,1–13; DOI10.4086/cjtcs.2016.002.
- Primary: [published manuscript](https://cjtcs.cs.uchicago.edu/articles/2016/2/cj16-02.pdf).
- Reviewed:14December2026. Focused Introduction, stated rank comparisons and opening rank-two proof. Full rank-three case analysis and separation proofs not audited.

## Relevant distinction

Nonnegative rank permits real nonnegative factors; binary rank requires binary
factors under ordinary arithmetic. Boolean covering uses different arithmetic.
The paper states equality of nonnegative and binary rank for total binary
matrices of nonnegative rank at most three, and separates the ranks beyond
that regime. These are existing structural distinctions, not new quantizer
theory.

Rank minimizes total factor count. It does not by itself preserve per-column
encoding sparsity, a mandatory identity dictionary, transition compatibility
or native numerical behavior. In particular, two additional features beside
an eighteen-dimensional identity basis do not constitute a rank-two matrix.
A conversion between factorizations needs a separate proof if source-update
costs must be preserved. The inspected results do not establish chip cycles,
energy, runtime quantizer quality or the optimality of a particular tensor
implementation. No computation was reproduced.
