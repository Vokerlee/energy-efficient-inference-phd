# Bucket elimination: A unifying framework for reasoning

- Citation key: `dechter1999bucket`.
- Rina Dechter. *Artificial Intelligence*113(1–2),41–85,1999.
- [DOI](https://doi.org/10.1016/S0004-3702(99)00059-4);
  [author-hosted primary PDF](https://ics.uci.edu/~dechter/publications/r76A.pdf).
- Reviewed14December2026: Introduction, Section2.1 adaptive-consistency
  construction, Section8 cost networks, Figure25 and Theorem11 statement.
  Other elimination variants, full proof dependencies and implementations
  were not independently audited or reproduced.

## Existing apparatus and transfer

The framework combines local functions and eliminates variables. Section8
expresses additive cost minimization as dynamic programming; its complexity
depends exponentially on adjusted induced width. Conditioning trades memory
against search. Construction and subsequent solution extraction are distinct.

Our finite source-pair score is already a sum of local factors. A fixed
safe-count requirement adds a constraint, while known source flags condition
variables. Therefore merely encoding native issue counts and source legality
in one factor model does not establish a new apparatus.

Factor representation matters: a single global count factor connects every
source variable; auxiliary prefix counters provide another representation
with different scopes and domain sizes. Neither a favorable graph width nor
a generic solver supplies cheap hardware observations, admissible FP8 actions
or energy prices. A useful specialization must establish more than this encoding.
