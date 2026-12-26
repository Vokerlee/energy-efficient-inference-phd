# Graph bisection algorithms with good average case behavior

- Citation key: `bui1987bisection`.
- T. N. Bui, S. Chaudhuri, F. T. Leighton and M. Sipser,
  *Combinatorica* 7, 171–191 (1987).
- [Publisher record](https://doi.org/10.1007/BF02579448) and
  [institutional abstract](https://pure.psu.edu/en/publications/graph-bisection-algorithms-with-good-average-case-behavior/).
  The cubic decision result was checked through
  [Díaz, Serna and Wormald, introduction and reference 6](https://users.monash.edu/~nwormald/papers/bisdreg.pdf#page=2)
  on 26 December 2026. The original reduction was not independently audited.

## Scope of use

The minimum bisection decision problem remains NP-complete for
3-regular graphs. On such graphs minimizing the cut for a fixed
half of the vertices is equivalent to maximizing the number of
edges induced by that half, by counting incident edge ends.

This supplies a bounded-degree control for the cost of choosing
which routes to fix under a hard budget. A reduction must still
realize the permitted incidence sets by valid activation values,
weights and requests. Worst-case complexity predicts neither the
difficulty of a particular compilation nor hardware latency.
