# Recycled Error Bits: Energy-Efficient Architectural Support for Higher Precision Floating Point

- Citation key: `nathan2013rebits`.
- Authors/inventors: Ralph Nathan; Bryan Anthonio; Shih-Lien Lu; Helia Naeimi; Daniel J. Sorin; Xiaobai Sun.
- Publication: arXiv:1309.7321v1, 27 September 2013.
- Source: [primary technical text](https://arxiv.org/pdf/1309.7321).
- Reviewed: 2026-12-12, full-text focused reading: Sections 5.2–7.2, Figures 3–6 and Table 1; unreproduced.

## Mechanism and comparison boundary

Exposes each addition's discarded error through an FPERR register. The design
tracks alignment loss and final rounding, with ISA access, bypassing and
renaming considerations. Example software accumulates these errors and folds
them into the result. Hardware and application evaluations have different
measurement/emulation boundaries; they are not target-array measurements.

This is a strong comparator for intrinsic error observation: paying for error
state can support correction rather than only detection and fallback. Register
traffic, error accumulation, normalization and pipeline costs must be counted.
The inspected design does not handle subnormals. It does not establish a cheap
whole-network activation-quantization certificate or our accelerator's energy.
