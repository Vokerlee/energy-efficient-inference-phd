# Near Optimal Bayesian Active Learning for Decision Making

- Citation key: `javdani2014hec`.
- Authors: Shervin Javdani; Yuxin Chen; Amin Karbasi; Andreas Krause; J. Andrew Bagnell; Siddhartha Srinivasa.
- Publication: AISTATS 2014, PMLR 33, pages 430–438.
- Primary: [paper](https://proceedings.mlr.press/v33/javdani14.pdf), [record](https://proceedings.mlr.press/v33/javdani14.html).
- Reviewed: 2026-12-12. Focused Sections 2–3.5, theorem statements and Section 4 opening; proofs and experiments not reproduced.

## Mechanism and comparison

HEC chooses tests until all consistent hypotheses share a successful decision.
Regions may overlap. Splitting hyperedges encode obstructions beyond pairs;
their elimination characterizes successful termination. The analysis assumes
a known prior and deterministic test outcomes; nonuniform costs are allowed.

This directly precedes observation-restricted numerical decisions. A
pairwise-only ambiguity checker can be insufficient when several numerical
actions are acceptable. Choosing a test by expected hyperedge reduction is
not a new hardware-control principle.

The inspected objective minimizes test cost, without terminal execution cost.
A universally safe fallback region permits immediate termination, so directly
including it would not optimize precision savings. Numerical semantics,
available test circuits and full execution costs still need specification;
their absence does not itself establish a novel extension.
