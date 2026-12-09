# Predicting Metamorphic Relation for Matrix Calculation Programs

- Citation key: `rahman2018matrixmr`.
- Authors: Karishma Rahman; Upulee Kanewala.
- Version: arXiv:1802.06863v1, 19 February 2018.
- Sources: [record](https://arxiv.org/abs/1802.06863v1); [primary text](https://arxiv.org/html/1802.06863).
- Reviewed: 2026-12-09; focused primary Sections 1–3.3 and Table 1. Predictive model not reproduced.

## Mechanism and comparison scope

Uses control-flow graphs, random-walk graph kernels and an SVM to predict
metamorphic-relation labels for matrix programs. The relation families include
permutation, additive and multiplicative changes. Metamorphic matrix testing
and predicting candidate relations are therefore established techniques.

The actual predicate matters: Table 1's permutative row predicts unchanged
output matrix size, rather than bitwise numerical equality after a paired
reduction-axis permutation. The inspected method does not instantiate a
history-preserving quantizer test or a reference-arithmetic distinguishability
certificate. That is a scoped comparison, not a claim that the wider testing
literature lacks such mechanisms.

Predicted relation labels need validation against operation semantics and
input conditions. An algebraic identity alone does not establish a finite
arithmetic oracle. Reported prediction accuracy remains author evidence.
