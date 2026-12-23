# Performance Assessment of Multiobjective Optimizers: An Analysis and Review

- Citation key: `zitzler2003assessment`.
- E. Zitzler, L. Thiele, M. Laumanns, C. M. Fonseca and V. G. da Fonseca. IEEE Transactions on Evolutionary Computation 7(2), 117–132 (2003).
- [IEEE record](https://doi.org/10.1109/TEVC.2003.810758) · [Definition 5](https://sop.tik.ee.ethz.ch/publicationListFiles/ztlf2003a.pdf#page=6).
- Reading scope: indexed primary-text excerpt for Definition 5 and its interpretation. The full article and other indicators were not assessed.

## Consequence for precision choices

The binary multiplicative epsilon indicator compares two sets of
positive objective vectors by asking which factor lets the first
cover each vector in the second. The column comparison in the
[gate analysis](../../notes/supporting/when-a-gate-changes-the-precision-choice.tex)
is this known measure. A column here is the error profile remaining
after one group is protected. The hardware question concerns which
profiles must still be possible when the gate is disclosed.
