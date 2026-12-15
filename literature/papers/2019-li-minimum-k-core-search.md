# Efficient Progressive Minimum k-Core Search

- Citation key: `li2019minimumcore`.
- Conggai Li; Fan Zhang; Ying Zhang; Lu Qin; Wenjie Zhang; Xuemin Lin.
  Proceedings of the VLDB Endowment13(3),361--374,2019.
  DOI: `10.14778/3368289.3368300`.
- [Primary paper](https://www.vldb.org/pvldb/vol13/p362-li.pdf).
- Reviewed15December2026: abstract and Introduction/problem scope.
  Optimization proofs, implementation and experiments were not audited.

## Existing optimization problem and boundary

The problem asks for a smallest core subgraph containing specified query
vertices. The authors distinguish it from largest-core computation and
propose a progressive search trading search effort against result size.

This prevents conflating a cheap largest admissible group with a cheap
minimum-cost group. Anchored query vertices, a nonempty unanchored action,
inclusion minimality and minimum cardinality are different requirements.
The paper's reported hardness is not transferred automatically between them.

For numerical adaptation, graph weights and thresholds must be derived
from an actual source/quantizer/receiver contract. Graph search time is not
target-device time or energy, and no numerical-control result was reproduced.
