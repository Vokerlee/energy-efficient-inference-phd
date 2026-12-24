# Min-cut optimal(*) recomputation (i.e. activation checkpointing) with AOTAutograd

- Citation key: `he2022aotcut`.
- Chillee (Horace He). PyTorch developer discussion, 10 January 2022.
- [Primary engineering account](https://dev-discuss.pytorch.org/t/min-cut-optimal-recomputation-i-e-activation-checkpointing-with-aotautograd/467). Reading scope limited to the fusion assumptions, excluded operators and max-flow/min-cut section. This is an implementation account.

## What carries over

A saved intermediate separates producers from later consumers. Memory movement can matter more than recomputing a fusible pointwise expression. This is a strong precedent for choosing what to retain. The [one-event program](../../notes/core/one-global-dependency-and-many-local-graphs.tex) additionally prices the time on each side, typed stores and mixtures of decisions across positions. A byte-minimal cut alone is insufficient to decide those costs.
