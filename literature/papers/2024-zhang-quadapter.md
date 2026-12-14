# Certified Quantization Strategy Synthesis for Neural Networks

- Citation key: `zhang2024quadapter`.
- Authors: Yedi Zhang; Guangke Chen; Fu Song; Jun Sun; Jin Song Dong.
- Publication: FM 2024, LNCS 14933, 343–362; DOI 10.1007/978-3-031-71162-6_18.
- Source: [open publisher text](https://link.springer.com/chapter/10.1007/978-3-031-71162-6_18).
- Reviewed: 2026-12-14. Introduction, Section 2 scope, Sections 3.1 and 3.3–3.5, and Section 5.1 discussion; no complete proof audit or solver reproduction.

## Mechanism and comparison boundary

Quadapter synthesizes fixed-point parameter quantization for a known network
and input/output property. Backward layer-preimage under-approximations,
constructed using MILP and adapted DeepPoly representations, constrain a
forward quantization procedure. The paper demonstrates robustness and
backdoor-freeness preservation.

Property-preserving quantization synthesis is therefore established prior art.
Its stated parameter-only scope differs from causal activation representation
and recovery decisions. That distinction alone establishes neither novelty nor
an efficient hardware observer. The reviewed construction does not supply a
runtime source-read or matrix-unit energy model.
