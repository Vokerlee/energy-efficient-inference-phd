# LightNobel: Improving Sequence Length Limitation in Protein Structure Prediction Model via Adaptive Activation Quantization

- Citation key: `han2025lightnobel`.
- Authors: Seunghee Han; Soongyu Choi; Joo-Young Kim.
- Version: arXiv2505.05893v1,9 May2025; ISCA2025, DOI10.1145/3695053.3731006.
- Source: [primary full text](https://arxiv.org/html/2505.05893v1).
- Reviewed:2026-12-06. **Full-text focused reading**, Sections4–7. Results not reproduced.

## Mechanism and comparison boundary

AAQ selects token scales and outlier positions at runtime. Activation groups
follow graph positions; dataset-based exploration chooses their inlier precision
and outlier budgets:8-bit/four,4-bit/four,4-bit/zero. This separates prepared
scheme selection from genuinely live quantization.

The RMPU uses four-bit chunks and reconfigurable adder trees; the VVPU provides
bitonic top-k, encoding and vector operations. Token alignment, scratchpads,
crossbars and scale-aware accumulation support the mixed records. It is not a
systolic partial-forwarding chain.

Live activation quantization with hardware outlier handling and variable resource
allocation is established. Distinguish it from a calibration-free row controller
using range resolution and bounded carries. Sorting, vector service, packet
alignment and accumulation remain mandatory costs. Reported synthesis/simulation
results are not target-chip measurements.
