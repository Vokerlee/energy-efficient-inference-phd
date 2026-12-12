# Scenario-Aware Dataflow: Modeling, Analysis and Implementation of Dynamic Applications

- Citation key: `stuijk2011sadf`.
- Authors: Sander Stuijk; Marc Geilen; Bart Theelen; Twan Basten.
- Publication: International Conference on Embedded Computer Systems: Architectures, Modeling and Simulation (SAMOS), 2011, pages 404–411; DOI 10.1109/SAMOS.2011.6045491.
- Sources: [primary author PDF](https://sstuijk.estue.nl/publications/samos11.pdf), [institutional record](https://research.tue.nl/en/publications/scenario-aware-dataflow-modeling-analysis-and-implementation-of-d/).
- Reviewed: 2026-12-12. Focused Introduction, Section II model, Section III-C buffer discussion and Section IV mapping/reconfiguration discussion; cited analysis proofs and tools not reproduced.

## Established apparatus and comparison boundary

Surveys scenario-aware dataflow as an existing compromise between dynamic
expressiveness, analysis and efficient implementation. Scenarios have dataflow
behavior and an allowed ordering; dependencies include resource constraints.
The more general model supports finer scenario changes and probabilistic
behavior. The inspected discussions include buffer reservation/release and
mapping or reconfiguration overhead.

Consequently, a finite-state menu of tensor execution modes with buffer and
switching costs is not a new general apparatus. Neither adding a scenario
actor nor inserting a statistics dependency proves novelty. Numerical modes
can potentially be encoded by graph/state expansion.

A substantive specialization would need a useful result about deriving,
reducing or synthesizing admissible mode behavior from explicit numerical
semantics and quality constraints, with observation cost retained. This is
an open application question here, not a claim that later dataflow or control
work lacks those capabilities. The survey is not the original proof of all
reviewed analyses. Its abstract task times and buffer metrics do not alone
supply measured AI-accelerator energy.
