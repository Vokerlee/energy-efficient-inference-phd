# Synchronization and Linearity

- Citation key: `baccelli1992synchronization`.
- Authors: François Baccelli, Guy Cohen, Geert Jan Olsder and Jean-Pierre Quadrat.
- Publication: Wiley, 1992.
- Sources: [authors’ online book](https://www.rocq.inria.fr/metalau/cohen/SED/book-online.html) and [repository record](https://repository.tudelft.nl/record/uuid%3A1add64d4-0dfc-4b5d-9db0-2d4be33dfeb3).
- Scope checked: Chapter 6, the max-plus input/output treatment of synchronized discrete-event systems.

## Relevance and boundary

Under fixed synchronization and service orders, the
input/output timing operator can be max-plus linear.
This is the established basis for replacing a timed
region by its boundary path delays. The
[accelerator substitution criterion](../../research/program/SERVICE.md#replacing-a-timed-region-under-bounded-release-skew)
uses those delays over a specified domain of correlated
arrivals. Numeric correctness, contention that crosses
the boundary, and reuse of physical addresses need
separate contracts.
