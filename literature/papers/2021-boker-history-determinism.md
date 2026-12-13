# History Determinism vs. Good for Gameness in Quantitative Automata

- Citation key: `boker2021history`.
- Authors: Udi Boker; Karoliina Lehtinen.
- Publication: FSTTCS 2021, LIPIcs 213, 38:1–38:20; [publisher](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSTTCS.2021.38).
- Primary: [author PDF](https://faculty.runi.ac.il/udiboker/files/hdvsgfg.pdf).
- Reading: focused Introduction, Section 2 conventions, Section 3 Definitions 1–3, Theorem 21 statement and Section 5 opening, 2026-12-14. Complete characterization proofs and synthesis reductions not audited.

## Mechanism and transfer

Resolving choices from the observed prefix and preserving a word's value are
distinct from merely computing that value. The paper separates exact-value,
threshold and pruning notions; quantitative history determinism and good for
gameness cannot be used interchangeably.

This is direct prior for numerical execution planners. A deterministic
optimal-cost analyzer does not automatically produce an attaining causal
instruction stream. Applying the results requires explicit finite-word,
min/max convention, buffer and commitment semantics. Bounded lookahead or
metadata access changes that information structure. No native performance or
regret guarantee follows from the analogy alone.
