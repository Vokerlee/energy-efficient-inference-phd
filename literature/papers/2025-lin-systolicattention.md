# SystolicAttention: Fusing FlashAttention within a Single Systolic Array

- Citation key: `lin2025systolicattention`.
- Authors: Jiawei Lin; Yuanlong Li; Guokai Chen; Thomas Bourgeat.
- Source/version: [arXiv:2507.11331v4](https://arxiv.org/html/2507.11331v4).
- Reviewed: 2026-12-04; **full-text focused reading**, Sections 2–6.

## Mechanism and relevance

FSA extends a weight-stationary array with upward forwarding, comparators and
per-PE interpolation support. It overlaps matrix products and online-softmax
operations within the array, avoiding intermediate exchanges with a separate
vector unit. Its ISA and Python interface expose distinct scratchpad,
accumulator and backing-memory tensors.

This is a direct baseline for attention dataflow proposals: eliminating
matrix/vector exchanges is already demonstrated. An external FP32 result port
need not constrain an intermediate that remains inside a fused array.

## Evidence and limits

Performance comparisons use a 128×128 array, 16-bit operands, FP32 accumulation,
head dimension 128 and unmasked sequences of length 2048–16384. RTL and 16 nm
synthesis support implementation claims; synthesis excludes SRAM and DMA.
The reported 12.07% extension fraction uses total FSA area as denominator,
equivalent to approximately 13.73% over the baseline array area.
This calculation uses the percentage column only. In both the HTML and
[PDF, Table 4](https://arxiv.org/pdf/2507.11331v4), the three extension-area
entries sum to 3,399,315 µm², whereas their printed subtotal is 2,029,891 µm².
The inconsistent subtotal must not be used as a calibrated hardware cost.

Preserved operation order does not imply bitwise equality: exp2 is approximated.
Full-model perplexity checks replace exp2 in a CUDA FlashAttention kernel;
they do not execute complete models on the full-size FPGA array. The reviewed
evaluation does not establish autonomous precision selection or whole-model
energy savings for visual or diffusion networks.
