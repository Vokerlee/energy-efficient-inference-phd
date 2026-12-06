# LUT-GEMM: Quantized Matrix Multiplication Based on LUTs for Efficient Inference in Large-Scale Generative Language Models

- Citation key: `park2024lutgemm`.
- Authors: Gunho Park and nine coauthors; complete list in the bibliography.
- Version: ICLR2024 conference paper.
- Source: [primary record](https://proceedings.iclr.cc/paper_files/paper/2024/file/a4f98ce85f440ee269b0df57b4368719-Paper-Conference.pdf).
- Reviewed:2026-12-06. **Full-text focused reading**, Section3.1 and AppendixB. Results not reproduced.


## Mechanism and comparison boundary

Uses binary-coded low-bit weights and full-precision activations. Repeated
activation subset sums are tabulated and selected by weight patterns. GPU
thread blocks construct tables from their current activation partition; shared
memory permits reuse within a block. Scaling and cross-block accumulation
remain necessary.

Table-based removal of redundant arithmetic is prior art. A cache of live
activation-carry patterns against one fixed weight bank reverses the lookup
orientation and admits only demanded results, but still needs a measured
reuse advantage. Table fills, random accesses, aggregation and capacity are
mandatory controls. The reported GPU results are not target-systolic timings.
