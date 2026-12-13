# Relational cost analysis in a functional-imperative setting

- Citation key: `qu2021arel`.
- Authors: Weihao Qu; Marco Gaboardi; Deepak Garg.
- Journal of Functional Programming 31, e27, 62 pages, 2021; DOI `10.1017/S0956796821000071`.
- [Author-hosted primary PDF](https://people.mpi-sws.org/~dg/papers/jfp21.pdf).
- Reviewed 13 December 2026: introduction, opening mapi example, difference-index specification, selected Section 3.5 synchronous/asynchronous rules and array-update discussion. Proofs, full implementation and evaluation not audited.

ARel combines relative-cost judgments with mutable-array pre/postconditions.
These record indices permitted to differ, rather than numerical distance.
Asynchronous reasoning and fallback to unary bounds already accommodate
structurally different computations; equality-preserving writes can remove
indices from the difference set.

Stateful arrays and unequal trajectories are therefore existing apparatus,
not our novelty. Tensor error magnitudes, paid observation acquisition and
hardware service still require justified models. This is a comparator, not
an expressiveness impossibility or reproduced performance result.
