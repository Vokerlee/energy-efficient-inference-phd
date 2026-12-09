# Pricing the Risk of Runtime Compression: Anytime-Valid Admission and a Served-Output Law for Compressed Serving State

- Citation key: `wei2026compressionrisk`.
- Authors: Fanzhe Wei; Li Liu.
- Version: arXiv2608.15810v1,16August2026; preprint.
- Source: [primary text](https://arxiv.org/html/2608.15810v1).
- Reviewed: 2026-12-09. Focused primary reading of the controlled-action scope in Section1, Section4 admission and Section7 served-output law, including their stated limitations. Complete proofs, Lean build and production reproduction not performed.

## Mechanism and comparison boundary

Uses an anytime-valid cumulative-loss admission account for runtime
compression. It explicitly distinguishes model-validation wealth from a bound
on failures of admitted actions; replacing a union budget changes the controlled
quantity and requires suitable conditional moment assumptions.

The delivered precision action is KV-write compression versus exact retention.
Expert-weight switching is designated future work, despite the broader framing.
A per-read gate law connects a retained witness to attention TV. The paper
separates that bridge from the unresolved instantiation of network-wide served-
logit propagation constants. A tight local witness does not automatically supply
those constants or a useful operating threshold.

This is a strong comparator for adaptive risk accounts and local-to-served
composition, rather than a demonstration that every runtime quantization problem
is solved. The inspected sections do not instantiate a code-native exp-free
probability monitor or target-array implementation. Deterministic local bounds
and probabilistic cumulative accounts answer different questions. Reported
measurements, artifacts and formal proofs were not independently reproduced.
