# Optimal Composition Ordering Problems for Piecewise Linear Functions

- Citation key: `kawase2016composition`.
- Authors: Yasushi Kawase, Kazuhisa Makino and Kento Seimi.
- Publication: ISAAC 2016, LIPIcs 64, 42:1–42:13; 7 December 2016.
- Source: [publisher and DOI](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ISAAC.2016.42), [primary PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol064-isaac2016/LIPIcs.ISAAC.2016.42/LIPIcs.ISAAC.2016.42.pdf).
- Reviewed 14 December 2026: introduction, problem definitions, Theorem 1 statement and Section 3 through Definition 9/Lemma 10. Remaining proofs and implementations were not audited or reproduced.

## Existing apparatus and transfer boundary

Affine composition ordering already has an algorithmic framework. The paper
defines a pairwise interchange relation and a fixed-point ordering parameter;
its general linear case is broader than positive expanding affine maps.

Mixed-radix magnitude bounds can be written as nested expanding affine maps.
Their free-order minimization therefore needs this existing comparator;
composition orientation and minimization direction must be derived explicitly.
Cached weight layouts, source readiness and paid observation can restrict the
permitted permutations. The paper does not establish a finite-FP8 placement,
FP32 accumulation or hardware-service guarantee. Its piecewise-linear hardness
results must not be transferred to this simpler restricted case.
