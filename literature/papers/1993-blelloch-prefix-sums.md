# Prefix Sums and Their Applications

- Citation key: `blelloch1993prefix`.
- Guy E. Blelloch. Chapter in *Synthesis of Parallel Algorithms*, 1993,
  pages 35–60; [author PDF](https://www.cs.cmu.edu/~guyb/papers/Ble93.pdf).
- Related earlier report: [CMU-CS-90-190, November 1990](https://www.cs.cmu.edu/afs/cs.cmu.edu/project/scandal/public/papers/CMU-CS-90-190.html).
- Reviewed 13 December 2026: author chapter Sections 1.1–1.2 and 1.4.1,
  including the first-order recurrence lifting and operator-cost discussion.
  Later recurrence applications and implementations were not reproduced.

## Existing construction and numerical boundary

Associative reduction/scan preserves operand order without requiring
commutativity. First-order recurrences can be lifted to a pair operator under
explicit algebraic conditions. Its operation costs enter the parallel bound;
encoding a recurrence does not make composition free.

Thus an associative summary or a parallel prefix over state transformations is
established machinery. A native rounding recurrence needs its own closed,
compact representation, valid domain and finite-arithmetic proof. Ordinary
floating-point addition does not inherit associativity from real addition.
Summary preparation, product availability, intermediate memory and rejected
contexts remain separate obligations. This reading supplies a strong baseline,
not proof that a particular parity/domain construction is new or practically
faster. No GPU or device timing was measured.
