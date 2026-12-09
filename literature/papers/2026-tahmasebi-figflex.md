# FIGFLEX: A Mixed-Precision FP-INT GEMM Accelerator Co-Designed with Low-Bit LLM Quantization

- Citation key: `tahmasebi2026figflex`.
- Authors: Faraz Tahmasebi; Haocheng Xu; Andrew Trauger; Yomal Perera; Zhenyu Tang; Nael Chowdhury; Sitao Huang.
- Version: arXiv:2610.30480v1, 21 October 2026.
- Source: [primary record and abstract](https://arxiv.org/abs/2610.30480v1).
- Reviewed: 2026-12-09; abstract and bibliographic record only. Full datapath, quantizer and evaluation not inspected.

## Reported mechanism and comparison scope

The abstract reports a precision-flexible FP-INT datapath using radix-four
shift/add partial-product reduction and a prepared mixed-precision weight
quantizer. It explicitly couples arithmetic representation and throughput.
Mixed floating/integer multiplication and support for variable integer widths
are consequently existing hardware-design comparators.

The stated operand roles are floating activations and integer weights.
Exchanging those roles does not create new multiplication mathematics;
stationarity, bandwidth, preparation and live decisions can nevertheless differ.
The abstract does not establish a current-activation policy or its absence
throughout the complete work. Inspect actual mechanisms before rejecting a
specific activation-focused combination.

Author-reported accuracy and whole-chip throughput-per-area are not reproduced
here and do not determine energy or throughput of another matrix interface.
