# Sensor Synthesis for POMDPs with Reachability Objectives

- Citation key: `chatterjee2017sensorsynthesis`.
- Authors: Krishnendu Chatterjee; Martin Chmelik; Ufuk Topcu.
- Version: arXiv:1710.00675v1, 29 September 2017.
- Source: [primary text](https://arxiv.org/pdf/1710.00675v1).
- Reviewed: 2026-12-12. Focused Abstract, Section 2 reachability/cost scope and Section 3 observation-completion Problem 1; SAT encoding, complexity proof and experiments not audited; no reproduction.

## Established apparatus and comparison boundary

Completes a partially defined observation function using a bounded number
of additional observation symbols, while requiring an almost-sure winning
policy with bounded memory. The inspected problem separates observation
capacity from controller memory; the stated reachability setup has no
transition costs or rewards.

Synthesizing both what can be observed and a small policy is therefore
established. A numerical application needs a substantive additional result
rather than replacing sensor names with statistics. The general observation
completion is not automatically realizable by an inexpensive arithmetic
operation on a streamed tensor. Conversely, adding runtime costs or numerical
semantics is not proof that the existing synthesis literature cannot encode
the problem. Almost-sure reachability does not itself certify a numerical
error tolerance or physical energy objective.
