# ULPPACK: Fast Sub-8-bit Matrix Multiply on Commodity SIMD Hardware

- Citation key: `won2022ulppack`.
- Jaeyeon Won; Jeyeon Si; Sam Son; Tae Jun Ham; Jae W. Lee.
- Proceedings of Machine Learning and Systems 4, 2022.
- [Primary paper](https://proceedings.mlsys.org/paper_files/paper/2022/file/e09d45e14e9ece7142217550ddd3c4d0-Paper.pdf).
- Reviewed 14 December 2026: Sections 3.1–3.3, packing bounds and local-accumulation discussion. Kernels and experiments not reproduced.

## Existing packed arithmetic and extraction costs

Two packing schemes place narrow operands in integer register fields. Their
width conditions prevent overlap during products and accumulation. Local
accumulation amortizes masking and shifting; wider results also increase
register pressure.

Arithmetic packing and guard fields are existing methods. Integer word width
is not floating-point significand precision, and extraction is not free.
Neither the published CPU timings nor a lower multiplication count establishes
energy or throughput on another fixed matrix interface.
