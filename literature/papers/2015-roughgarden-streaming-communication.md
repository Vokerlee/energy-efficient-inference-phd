# Communication Complexity (for Algorithm Designers): streaming state

- Citation key: `roughgarden2015streaming`.
- Tim Roughgarden, CS369E Lecture 2, 15 January 2015.
- [Primary lecture](https://theory.stanford.edu/~tim/w15/l/l2.pdf),
  [collected notes record](https://arxiv.org/abs/1509.06257).
- Reviewed 13 December 2026: introduction and stream-state reduction, the
  deterministic counting discussion in Section 3, and Section 4 through the
  Index definition and Theorem 4.1 statement. The randomized theorem's proof,
  later reductions and full collected notes were not independently audited.

## Existing acquisition-memory lower-bound method

The state of a streaming algorithm after a prefix can be transmitted as a
one-way message. The receiver continues on a future input; distinguishable
future answers therefore constrain the retained state. This is already a
standard technique for Boolean outputs, including the Index problem.

Consequently one output bit or a compact completed descriptor does not imply
small working memory during acquisition. A numerical application must supply
its actual rounded arithmetic, allowable future inputs, query timing and access
contract. The generic counting argument is not new scientific apparatus. Our
deterministic native construction does not automatically inherit the stronger
randomized Index bound without a suitable reduction and error model. Rereading,
regeneration, external logs and known incoming states also change the problem.
