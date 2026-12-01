# Post-Training Quantization via Residual Truncation and Zero Suppression for Diffusion Models

- Citation key: `kim2025quartz`.
- Authors: Donghoon Kim; Dongyoung Lee; Ik Joon Chang; Sung-Ho Bae.
- Version: arXiv:2509.26436v1, submitted 2025-09-30.
- Source: [primary full text](https://arxiv.org/html/2509.26436v1).
- Reviewed: 2026-12-01; Sections 3–4.4 and Appendices C–D.

## Mechanism and comparison boundary

QuaRTZ first produces INT8 codes, then uses subgroup leading-zero information
to choose a shared shift and retain a signed four-bit payload. Flags accompany
the packed values. Shifting discards low bits in larger-range groups: this is
not universally lossless compression of arbitrary INT8 codes. Calibration and
scale preparation vary with the evaluated diffusion setup.

Already demonstrates a two-stage integer representation with live subgroup
flags, packed transfers and multiplication/accumulation treatment. Compare
flag granularity and restored integer operands before claiming a new codec.
Its native INT4 kernel applies group shifts during accumulation; a fixed K256
INT8 array needs a separate compatibility/cost analysis. Appendix D also
separates multiplier, shifter and register/accumulation costs, illustrating
why multiplier savings alone do not price a whole datapath. Reported GPU
latencies and MAC-unit power are not on-chip SRAM or full-array energy.
No kernel or quality results were reproduced.
