# Counterexample-Guided Abstraction Refinement for Symbolic Model Checking

- Citation key: `clarke2003cegar`.
- Authors: Edmund Clarke; Orna Grumberg; Somesh Jha; Yuan Lu; Helmut Veith.
- Publication: Journal of the ACM 50(5), 752–794, 2003; DOI 10.1145/876638.876643.
- Source: [primary text](https://www.cs.cmu.edu/~emc/papers/Papers%20In%20Refereed%20Journals/Counterexample-guided%20abstraction%20refinement.pdf#page=1).
- Reviewed: 2026-12-12. Focused Section 2.4 preservation statement, Section 3 existential abstraction and Section 4.1 algorithm; refinement optimality proofs not audited; no reproduction.

## Established apparatus and comparison boundary

Defines abstractions relative to a specification and uses a simulation relation
to justify preservation of the specified universal temporal properties.
The loop checks an abstract model, tests a reported counterexample against the
concrete model and refines an abstraction when that counterexample is spurious.

Property-dependent fidelity and selective refinement are therefore established
principles. Calling them claim-preserving simulation does not create novelty.
Composition can introduce extra abstract behavior; independently adequate
component descriptions need explicit relational checks.

A possible AI-system application concerns the cost of obtaining sufficient
evidence for a design comparison when numerical semantics can change adaptive
control and execution granularity. Such work needs an actual additional bound,
specialized synthesis result or verified capability relative to existing
abstraction/refinement and multifidelity methods. Merely encoding a comparison
as a proposition is insufficient. The inspected model-checking statements do
not by themselves provide measured statistical guarantees or accelerator
energy estimates.
