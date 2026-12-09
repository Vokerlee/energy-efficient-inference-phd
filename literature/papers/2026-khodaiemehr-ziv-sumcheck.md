# Ziv Meets Sumcheck: Zero-Knowledge Proofs of Floating-Point LLM Inference

- Citation key: `khodaiemehr2026zivsumcheck`.
- Authors: Hassan Khodaiemehr; Khadijeh Bagheri; Chen Feng.
- Version: arXiv2611.29188v1, 22November2026; preprint.
- Source: [primary text](https://arxiv.org/html/2611.29188v1).
- Reviewed: 2026-12-09. Primary reference definition, SectionIII propositions, TableIII and SupplementS-III native-kernel discussion; cryptographic proofs not audited.

## Mechanism and comparison boundary

The reference rounds each exact dot product once. A Ziv interval test
can certify agreement with this canonical result; it does not reproduce an
arbitrary ordered native accumulation. The reported binary32 order-agnostic
guard rejects1.5%–99.7% across tested operator classes, despite much rarer
native/canonical disagreements. These are source measurements, not ours.

SupplementS-III identifies tighter order-specific certification as unresolved.
That statement motivates a precise subproblem, not a novelty guarantee for any
adaptive simulator. Canonical rounding, a specified native instruction and a
custom hardware arithmetic contract require separate comparisons. The full
proof system has explicit unproved security hypotheses; no artifact was run.
