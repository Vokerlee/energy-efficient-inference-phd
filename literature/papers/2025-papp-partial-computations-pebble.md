# The Impact of Partial Computations on the Red-Blue Pebble Game

- Citation key: `papp2025partialpebble`.
- Pál András Papp; Aleksandros Sobczyk; Albert-Jan N. Yzelman.
- Version: [arXiv:2506.10854v1](https://arxiv.org/abs/2506.10854v1),
  12 June 2025; [primary text](https://arxiv.org/html/2506.10854v1).
- Reviewed 13 December 2026: Section 3 model, Section 4 opening/Propositions
  4.1–4.3, Section 6.1 definitions and Lemma 6.4 proof/Theorem 6.5.
  Theorem 6.10 statement inspected; its application proof, complexity reductions,
  recomputation variants and experiments were not validated or reproduced.

## What “partial” means here

An unfinished node accumulates selected predecessor contributions; it may feed
successors only after completion. Clean/dirty red pebbles, marked edges and
save/delete rules track state. This is partial reduction, not a progressively
more accurate numeric encoding. The principal analysis is one-shot.

Ordinary vertex partitions do not automatically provide valid lower bounds
for this game. The paper develops edge partitions and reports a classical
matrix-multiplication bound for its model. These are existing tools, not an
unexplored generalization merely because an accelerator accumulates blocks.
A native reference also needs a legal arithmetic order: free partial computation
in the I/O game does not prove bit-identical floating-point reassociation.
Variable widths, approximation, service costs and dynamic observations require
separate explicit contracts.
