# Liveness with (0,1, infinity)-Counter Abstraction

- Citation key: `pnueli2002counterabstraction`.
- Authors: Amir Pnueli; Jessie Xu; Lenore Zuck.
- Publication: CAV2002, LNCS2404,107–122; DOI10.1007/3-540-45657-0_9.
- Sources: [publisher abstract and metadata](https://link.springer.com/chapter/10.1007/3-540-45657-0_9); [author publication list](https://www.cs.uic.edu/~lenore/publications.html).
- Reviewed14December2026: **primary abstract/metadata only**. Full fairness construction, proof and experiments were not read or reproduced.

## Established mechanism and scope limit

The stated method replaces populations of process states by counters
saturated at two, with fairness requirements supporting liveness conclusions.
Using counts rather than individual component identities is therefore a
long-established abstraction approach.

That stated liveness contract is different from preserving exact weighted
resource scores. Counts two and three already have different unit-weight
costs, although the saturated abstraction merges them. This elementary
comparison is not a flaw in the paper or a claim that counter-abstraction
methods cannot be extended to costs. A numerical application must specify
which aggregate values, reachable histories and future updates its own
resource claim requires. The abstract alone supplies no such algorithm.
