# Open-VC Attention

- Citation key: `machgen2026openvc`.
- Authors: MachGen contributors.
- Version: implementation revision `2e03d3eae851c08f1d4877f4304c27529f7d73a8`, inspected2026-12-09; not a new peer-reviewed paper.
- Source: [pinned repository](https://github.com/MachGen/open-vc-attention/tree/2e03d3eae851c08f1d4877f4304c27529f7d73a8).
- Reviewed: Architecture, benchmarking and performance documentation at this revision via GitHub contents API. Kernel correctness, technical-report proofs and GPU results not reproduced.

## Mechanism and comparison boundary

Implements ExpCast with matched quantized numerator/denominator weights,
packed values, fused preparation and a key traversal that visits nearby
positions early without skipping blocks. Optional value-residual repair
duplicates selected keys, appends residual value rows and restores the
original denominator. Extra rows and products are paid work.

Source diagnostics identify Q/K quantization as the dominant error on one
sensitive MiniMax-H3 layer. A bound on probability-code error alone therefore
does not certify the complete attention path. Other layers need their own
evidence; this example is not a universal error ranking.

The reference captures are explicitly private. Public JSON records and a
random-input benchmark cannot reproduce their value geometry. Reported GPU
latencies do not establish another array's timing or energy. Fixed output
width, buffer residency, repair traffic and arithmetic remain transfer costs.
