# MCBP: A Memory-Compute Efficient LLM Inference Accelerator Leveraging Bit-Slice-enabled Sparsity and Repetitiveness

- Citation key: `wang2025mcbp`.
- Authors: Huizheng Wang et al.
- Version: arXiv2509.10372v1, 12 September 2025.
- Source: [primary full text](https://arxiv.org/html/2509.10372v1).
- Reviewed: 2026-12-07. **Full-text focused reading**, Sections3.1 and4.2–4.4. Results not reproduced.

## Mechanism and comparison boundary

Groups bit-sliced operands to share intermediate additions across repeated
patterns. A configurable CAM matcher identifies equal patterns; explicit
merge buffers and reconstruction adders produce the outputs. A separate
bit-oriented coding/layout scheme aligns compression with execution and SRAM
bank access. Pattern matching, storage and dataflow are hardware mechanisms,
not solely offline algorithm suggestions.

This is prior art against broad claims of combining repetition detection,
partial-sum reuse and compressed data paths. A current-activation correction
cache would still need different workload, exact scope and complete cost
validation. Group width, matching, buffer traffic and reconstruction can
consume the savings. Reported LLM accelerator comparisons do not establish
benefit for image/video networks or an unchanged systolic array.
