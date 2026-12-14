# An n^(5/2) Algorithm for Maximum Matchings in Bipartite Graphs

- Citation key: `hopcroft1973matching`.
- John E. Hopcroft and Richard M. Karp. *SIAM Journal on Computing* 2(4),
  225–231, 1973; [DOI 10.1137/0202019](https://doi.org/10.1137/0202019).
- Primary: [paper scan](https://web.eecs.umich.edu/~pettie/matching/Hopcroft-Karp-bipartite-matching.pdf).
- Reviewed 14 December 2026: Introduction, Corollary 1, Algorithm A and
  Corollary 5; Section 3, Algorithm B and the local cost discussion. Complete
  earlier proof dependencies and implementation were not independently audited
  or reproduced.

## Mechanism and transfer

The established algorithm groups shortest augmenting paths into phases and
constructs a bipartite maximum matching within a stated
O((edges + vertices) sqrt(vertices)) operation bound.

This is a compiler/analysis baseline for a derived source-pair graph, rather
than a new matching method. A matching can support a robust native-work
certificate while leaving the actual safe operand pairs unknown. Algorithm
complexity does not establish a hardware deadline, energy gain or free
acquisition of current activation statistics.
