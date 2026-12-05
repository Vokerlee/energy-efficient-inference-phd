# Efficient Sparse Matrix-Vector Multiplication on CUDA

- Citation key: `bell2008spmv`.
- Authors: Nathan Bell; Michael Garland.
- Publication: NVIDIA Technical Report NVR-2008-004, 11 December 2008.
- Primary sources: [NVIDIA record](https://research.nvidia.com/publication/2008-12_efficient-sparse-matrix-vector-multiplication-cuda), [report PDF](https://www.nvidia.com/docs/IO/66889/nvr-2008-004.pdf).
- Reviewed: 2026-12-05. **Focused primary full-text reading: Sections 3.2, 3.4, 3.5, 4.2 and 4.5**; not the entire report. Section 3.4 was additionally checked for CSR pointers and canonical row structure.

## Contribution and relevance

Explains ELLPACK padding, explicit indices, indirect vector reads and hybrid
ELL/COO selection. Work distribution matters in addition to nonzero density.
The report supports comparing representations and measuring unused slots,
index traffic and gather obligations in sparse quantization corrections.

## Comparison boundary

These are established sparse formats and scheduling principles. Our
output-column-aligned correction corresponds to sparse rows after transposition;
that convention is not a new format. Historical GPU timings and the paper's
empirical ELL/COO threshold do not determine a matrix-array/vector-unit cost
ratio. Actual bank ports, multicast, preparation and accumulator residency must
be stated separately. No published performance results were reproduced.
