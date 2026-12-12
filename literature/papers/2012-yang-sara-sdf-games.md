# Playing Games with Scenario- and Resource-Aware SDF Graphs Through Policy Iteration

- Citation key: `yang2012sarasdf`.
- Authors: Yang Yang; Marc Geilen; Twan Basten; Sander Stuijk; Henk Corporaal.
- Publication: DATE 2012, pages 194–199; DOI 10.1109/DATE.2012.6176462.
- Source: [primary author PDF](https://tbasten.estue.nl/papers/date2012yy_final.pdf).
- Reviewed: 2026-12-12. Focused Introduction and Section II problem statement; game construction proofs, policy iteration and experiments not audited or reproduced.

## Established apparatus and comparison boundary

The stated problem synthesizes a runtime controller against possible input
scenario sequences under resource and throughput constraints. Environment
and controller have distinct choices; a mean-payoff throughput game supplies
the synthesis formulation. Control can change scheduling and configuration.
Thus resource-aware adaptive policy synthesis is already established.

The inspected setup supplies scenario types and their allowed sequences.
Its introduction discusses input-type identification separately from the
controller problem. For a numerical application, the availability and cost
of identifying a safe action must therefore be specified, together with
quality semantics and state evolution. An omniscient scenario label cannot
silently stand for an inexpensive numerical observation.

This scope difference neither proves novelty nor shows that dataflow games
cannot encode observers or additional state. Partial-observation and active
sensing game literature are necessary comparisons before claiming a new
apparatus. No throughput guarantee here transfers to an AI accelerator
without a valid task, resource and numerical model.
