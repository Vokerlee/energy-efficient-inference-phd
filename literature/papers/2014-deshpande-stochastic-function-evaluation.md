# Approximation Algorithms for Stochastic Boolean Function Evaluation and Stochastic Submodular Set Cover

- Citation key: `deshpande2014sbfe`.
- Authors: Amol Deshpande; Lisa Hellerstein; Devorah Kletenik.
- Publication: SODA 2014, pp. 1453–1466; DOI 10.1137/1.9781611973402.107.
- Source: [preprint, version 2](https://arxiv.org/html/1303.0726v2).
- Reviewed: 2026-12-12. Focused Introduction, Sections 2–3, Section 4.1 assignment-feasible utility and Section 4.2 threshold formulation; approximation proofs and implementations not audited.

## Established apparatus and comparison boundary

Unknown Boolean variables have test costs and a known product distribution.
Evaluation stops when observed values determine the function; the next test
may depend on earlier outcomes. The paper connects such evaluation to
submodular certificate acquisition, discusses established optimal conjunction
and disjunction orders, and presents threshold and ranking methods.

Numerical decision predicates can therefore have stronger baselines than
reading every variable. Fixed-order early stopping must be separated from
adaptive ordering. Applying the framework requires explicit predicates,
observation costs and distribution assumptions. A certificate utility and
the hardware benefit obtained after certification are different functions;
increasing returns in the latter do not establish failure of submodularity
in the former.
