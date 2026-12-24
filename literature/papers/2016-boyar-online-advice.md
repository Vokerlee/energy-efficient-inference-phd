# Online Algorithms with Advice: A Survey

- Citation key `boyar2016advice`.
- Joan Boyar, Lene M. Favrholdt, Christian Kudahl, Kim S. Larsen and Jesper W. Mikkelsen. ACM SIGACT News 47(3), 2016.
- Reading scope. [Survey PDF](https://www.cs.toronto.edu/~bor/2421f19/papers/boyar-survey.pdf), introduction, advice model and examples of partial information. A survey establishes terminology here.

## Decision affected

The amount of information about later requests supplied to an online algorithm is a separate resource. An upper bound from an oracle does not demonstrate that a producer can compute and deliver that information in time.

## Boundary

The [reservation example](../../notes/core/when-one-result-slot-replaces-advance-information.tex) fixes a single initial message, known flag count, common deadline and irreversible decisions. Distinguish the total information supplied in advance from the number of bits on a reused control wire. Counting distinguishable continuations is an established proof tool.
