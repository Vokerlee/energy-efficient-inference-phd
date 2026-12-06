# BlockDialect: Block-wise Fine-grained Mixed Format Quantization for Energy-Efficient LLM Inference

- Citation key: `jang2025blockdialect`.
- Authors: Wonsuk Jang; Thierry Tambe.
- Version: arXiv2501.01144v5,24July2025; ICML2025.
- Source: [primary text](https://arxiv.org/html/2501.01144v5).
- Reviewed: 2026-12-06. **Focused primary reading**, §§3.1–3.3,4.3; unreproduced. Earlier v1 was inspected before locating v5; claims here use v5.

## Mechanism and boundary

Live activation blocks select integer-compatible FP4 variants without a sample
calibration dataset. A maximum narrows the format pair; logic counts values
in beneficial intervals to choose between them. Fixed-point intermediate
values service selection and quantization. Prepared weight choices and
profile-informed format design do not make this activation selector offline.

SystemVerilog quantization/dequantization modules are synthesized separately
from MAC comparisons, using different process/frequency settings. These are
hardware implementations, not whole-chip energy measurements. Integer block
products still require cross-block scale retirement and accumulation.

Cheap online format selection, shared checking logic and integer-compatible
codes already have concrete precedent. A distinct contribution needs a tested
physical scheduling, representation or end-to-end benefit beyond those ideas.
