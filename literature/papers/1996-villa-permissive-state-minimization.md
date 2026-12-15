# State Minimization of FSM's with Implicit Techniques

- Tiziano Villa, Timothy Kam, Robert K. Brayton and Alberto L. Sangiovanni-Vincentelli; UCB/ERL M96/17, 17 April 1996.
- Citation key: `villa1996stateminimization`.
- [Primary technical report](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1996/Archive/ERL-96-17.pdf).
- Focused reading, 15 December 2026: introduction and Section 2 definitions/closed-cover theorem statements. BDD algorithms, cited proofs and experiments not audited.

## Relevant scope

The specification permits several behaviors; synthesis selects a contained
deterministic behavior. Closed covers already express compatible outputs and
successors. Preserving every permitted behavior is a different task.

This supplies a sequential synthesis baseline for permissive numerical
controllers. Minimum logical state count does not determine native update
work, retained word widths, source traffic or deadline feasibility.
