# On Sketching Quadratic Forms

- Citation key: `andoni2015quadraticforms`.
- Authors: Alexandr Andoni; Jiecao Chen; Robert Krauthgamer; Bo Qin; David P. Woodruff; Qin Zhang.
- Version: author-hosted manuscript dated 18 December 2015; arXiv:1511.06099.
- Source: [primary manuscript](https://www.cs.cmu.edu/afs/cs/user/dwoodruf/www/ackqwz16.pdf).
- Reviewed: 2026-12-11. **Focused primary reading**: abstract, introduction, Section 1.1 and Table 1's problem/guarantee classifications. Later algorithms and lower-bound proofs not independently audited.

## Mechanism and comparison boundary

Studies prepared matrix summaries for quadratic-form queries. Distinguishes
success for each fixed query from simultaneous success for all queries;
matrix class substantially changes the storage requirements. PSD and graph
Laplacian cases have different guarantees and bounds.

For a fixed receiver, output-error energy is a PSD quadratic form in the
source error. Prepared weight summaries are therefore direct prior. General
PSD storage lower bounds cannot be imported unchanged to bounded-rank
receivers, restricted quantization errors or additive one-sided certificates.
Sketch size alone also does not price coefficient delivery, query arithmetic,
buffering or finite hardware errors. Reused feedback-dependent inputs require
a validity argument beyond the fixed-query success statement.
