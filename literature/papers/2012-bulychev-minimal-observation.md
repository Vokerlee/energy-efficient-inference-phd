# Controllers with Minimal Observation Power (Application to Timed Systems)

- Citation key: `bulychev2012observation`.
- Authors: Peter Bulychev; Franck Cassez; Alexandre David; Kim G. Larsen; Jean-François Raskin; Pierre-Alain Reynier.
- Version: arXiv:1207.1276v1, 2 July 2012.
- Source: [primary text](https://arxiv.org/pdf/1207.1276v1).
- Reviewed: 2026-12-12. Focused Introduction and Section 4, Definition 6; timed-game algorithms, undecidability proof and experiments not audited; no reproduction.

## Established apparatus and comparison boundary

Selects a subset of available observation predicates that permits a winning
controller while minimizing a monotone set cost. The cost is a static property
of the controller's observation power; the introduction distinguishes it from
runtime sensor activation and execution costs.

Joint observation and controller design is therefore established. Adding a
finite menu of numerical predicates does not alone create a new apparatus.
A numerical specialization must justify predicate semantics, acquisition
arithmetic, readiness, retained state and quality/resource objectives.
Those additions can potentially be encoded by extending the game and do not
prove an expressive gap. Do not transfer a static subset optimum to a minimum
runtime-energy claim, or the paper's stated infinite-predicate undecidability
result to every finite numerical observer problem.
