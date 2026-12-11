# Certunda: Certified Rounding for Bit-Identical LLM Inference Across Independent Implementations

- Citation key: `zhang2026certunda`.
- Authors: Yunqi Zhang; Vassil Dimitrov; Shaileshh Bojja Venkatakrishnan; Shayan Hamidi Dehshali.
- Version: arXiv2612.12468v1, 8 December 2026; preprint.
- Source: [primary text](https://arxiv.org/html/2612.12468v1).
- Reading: focused Sections 3.2, 4.1–4.4, 4.6 and 7.6, 2026-12-11; unreproduced.

## Mechanism and comparison

An operation/rounding-point specification defines bit-identical inference. Fast matrix arithmetic supplies an enclosure; matching rounded interval endpoints certify a correctly rounded output. Ambiguous values are recomputed at higher precision or exactly. Chunk bounds use an explicit hardware arithmetic model validated on the evaluated GPUs.

This is direct prior for adaptive numerical fidelity and certified recomputation, relevant beyond the paper's LLM examples. It certifies a specified rounded result after computation, rather than choosing an activation representation before GEMM under a permitted nonzero error budget. Calibration-free conditional quantization and correctly rounded execution are different contracts.

The claimed guarantee depends on the specification and hardware-model assumptions. Certification, vector bookkeeping and recomputation are paid: Section 7.6 reports substantial compute-bound overhead, not a speedup over ordinary vendor GEMM. Faster execution than exact accumulation does not establish faster conventional inference. No device-independent theorem or target-chip energy result is inferred from its empirical GPU validation.
