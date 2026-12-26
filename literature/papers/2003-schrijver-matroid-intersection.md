# Matroid intersection

- Citation key: `schrijver2003intersection`.
- Alexander Schrijver, *Combinatorial Optimization*, chapter 41,
  Springer, 2003. Theorem 41.1, attributed to Jack Edmonds (1970).
- [Chapter excerpt](https://page.math.tu-berlin.de/~felsner/Lehre/SemMatS/Literatur/1-A.3.b.pdf)
  and [EECS 495, Lecture 9](https://immorlica.com/combOpt/lec9.pdf).
- Reviewed 26 December 2026. Scope limited to the statement,
  attribution and the rank formulation for two independence systems.

## Established result

The largest set independent in both matroids has size equal to
the minimum sum of the first rank on a subset and the second rank
on its complement. For represented matroids an independent set and
a partition can certify the two sides by ordinary matrix ranks.

## Use and limits

A common row minor can witness a local interaction. The complementary
partition can suggest which positions to aggregate and which to
describe separately. This differs from selecting an additive set
of observations by [one greedy order](1971-edmonds-matroid-greedy.md).
The theorem supplies neither a communication lower bound nor a
program implementing that partition. Both have to follow from
the tensor operations. An extension to three rank systems would
require another argument.
