# Characterizing simulation relations through control architectures in abstraction-based control

- Citation key: `calbert2026interfaces`.
- Authors: Julien Calbert; Antoine Girard; Raphaël M. Jungers.
- Inspected version: [arXiv 2410.06083v2](https://arxiv.org/html/2410.06083v2), 2 April 2026; first version 2024. The year identifies the reviewed revision.
- Reviewed: 2026-12-14. Sections 3.1–3.3, Definitions 3.6/3.12, Theorems 3.15/3.19 and Corollary 3.20 statements, plus Section 4.1 discussion. Full proofs, constructions and experiments not audited; numbering follows v2.

## Established mechanism and comparison boundary

Relates simulation relations to the controller architectures they permit.
Interfaces make memory and the variables used for concrete action selection
and state updates explicit. Theorems give two-way characterizations under
their stated premises. Runtime abstraction lookup and retained abstract
state enter the concretization-complexity discussion.

This directly limits claims that information availability or controller
realization is a missing general abstraction. A numerical specialization
needs additional constructive results and operational costs. The reviewed
framework is not itself a native arithmetic, tensor-transfer or energy model.
