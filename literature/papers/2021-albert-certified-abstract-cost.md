# Certified Abstract Cost Analysis

- Citation key: `albert2021abstractcost`.
- Authors: Elvira Albert; Reiner Hähnle; Alicia Merayo; Dominic Steinhöfel.
- FASE 2021, LNCS 12649, pages 24–45; DOI `10.1007/978-3-030-71500-7_2`.
- [Primary PDF](https://link.springer.com/content/pdf/10.1007/978-3-030-71500-7_2.pdf).
- Reviewed 13 December 2026: opening introduction, Sections 3.1–3.2 definitions, opening 3.3, Theorem 1 statement and opening 4.2 invariant discussion. Proof dependencies, full inference/certification and evaluation not audited.

QAE analyzes schematic programs whose placeholders have permitted read/write
locations and cost dependencies. Legal instantiations must respect those
contracts. Generic instruction costs accumulate over traces; inductive cost
invariants support certified transformation comparisons.

Parameterized primitives, explicit effects and cost contracts therefore
already have an apparatus. Substituting GEMM placeholders is not itself a
new framework. A tensor-specific contribution needs useful new transfer or
acquisition laws and an independently justified resource model; this review
reproduces neither certification nor hardware energy.
