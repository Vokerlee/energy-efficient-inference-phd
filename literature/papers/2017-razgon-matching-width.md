# On Oblivious Branching Programs with Bounded Repetition that Cannot Efficiently Compute CNFs of Bounded Treewidth

- Citation key: `razgon2017oblivious`.
- Igor Razgon. Theory of Computing Systems 61, 755–776 (2017).
- [Published article](https://doi.org/10.1007/s00224-016-9714-0) · [Full text](https://arxiv.org/pdf/1510.02951).
- Reading scope: Section 5 of the preprint, the settled cover condition, Lemma 4, the construction in Theorem 7 and the beginning of Section 5.1. The branching program lower bounds were not assessed.

## What carries over

The sequence of minimum covers at successive cuts of a vertex order
can be chosen consistently. A path decomposition can use neighboring
covers together. Consequently consistency of the covers and a factor
of two from taking their union have a direct precedent.

The [projection derivation](../../notes/core/memory-while-opening-shared-projections.tex)
uses fixed input arrival, fixed final uses and record sizes. It gives
a weighted argument and asks a further question about the allocation
during the first contribution to the last unopened output. Its exact
switch and spill formulas require the specified common input stream.
