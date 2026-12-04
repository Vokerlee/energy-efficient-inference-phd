# VerSA: Versatile Systolic Array Architecture for Sparse and Dense Matrix Multiplications

- Citation key: `seo2024versa`.
- Authors: Juwon Seo; Joonho Kong.
- Publication: Electronics 13(8), 1500, 2024; DOI 10.3390/electronics13081500.
- Source: [publisher full text](https://www.mdpi.com/2079-9292/13/8/1500).
- Reviewed: 2026-12-04. Status: **full-text focused reading**, §§4.1–4.4 and evaluation setup.

## Mechanism and comparison boundary

Adds intermediate output paths and SRAM buffers between groups of systolic
rows. Sparse mode operates subarrays independently and terminates shortened
reductions early; dense mode connects them through added pipeline stages.
Software first condenses weight columns and later restores output-column
indices and sums partial matrices. This preparation differs from a live
activation-driven sparse layout.

The implementation uses Verilog, 32 nm logic synthesis and CACTI7 buffer
estimates, with INT8 MACs and 128×128/256×256 arrays. These are implementation
estimates, not fabricated-chip energy measurements. Output restoration and
extra buffering are real comparison requirements even where the paper argues
their overhead is small.

Useful prior art for configurable subarrays, sparse/dense modes and early
partial emission. Its mechanism does not automatically exploit arbitrary
individual activation zeros. Compare live metadata preparation, bandwidth,
partial-sum ordering and dense-mode overhead before transferring the design
to current-input precision or convolution selection.
