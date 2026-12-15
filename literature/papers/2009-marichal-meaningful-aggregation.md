# Meaningful aggregation functions mapping ordinal scales into an ordinal scale: a state of the art

- Citation key: `marichal2009aggregation`.
- Authors: Jean-Luc Marichal; Radko Mesiar.
- Version inspected: arXiv:0903.2434v1, revised 13 March 2009.
- [Primary text](https://arxiv.org/html/0903.2434v1).
- Focused reading, 15 December 2026: introduction, Definition 3.1, Definition 4.1 and Propositions 4.1–4.2 statements. General characterization proofs and later finite-chain results were not audited.

## Existing apparatus

The survey studies functions whose outputs transform consistently with changes
of input scale. Lattice polynomials built from projections, minimum and maximum
are established examples. Under the stated domain and regularity conditions,
the paper gives corresponding characterizations.

This is an adjacent-field baseline for claims about computation commuting with
a numerical representation. A commuting equation or min/max composition rule
does not by itself establish a new scientific apparatus.

## Transfer boundary

The transformation class matters. Order-preserving changes of scale, their
continuous nondecreasing extensions and one specific discontinuous rounding
map are distinct contracts. A characterization for all transformations in the
paper's class cannot be applied automatically to a restricted numerical family.
Conversely, an additional compatible primitive still needs its own proof and
native representation/cost analysis. No numerical implementation or hardware
performance was reproduced in this reading.
