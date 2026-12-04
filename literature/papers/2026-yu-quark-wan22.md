# Quark Mixed-Precision Quantization for Wan2.2 Video Generation on AMD Instinct GPUs

- Citation key: `yu2026quarkwan22`.
- Authors: Xiao Yu; Bowen Bao; Xinjun Niu; Wei Luo; Spandan Tiwari; Ashish Sirasao.
- Publication: AMD technical blog,2026-11-04; not a peer-reviewed paper.
- Source: [primary report](https://rocm.blogs.amd.com/artificial-intelligence/quark-wan22-mixed-precision/README.html).
- Reviewed: 2026-12-04. Status: **full-text focused reading**, formats, block selection and evaluation sections.

## Mechanism and comparison boundary

Dynamic MXFP4 activation quantization coexists with calibration-selected block
precision: captured BF16 inputs and block-output SQNR select W4A8 promotions
separately for the two denoising experts. Calibration and evaluation prompts
are disjoint. The reported W4A8 comparisons use QDQ emulation for quality,
not native performance measurements.

Use as a current generative-model evaluation baseline: cover both experts,
compare fixed policies on held-out prompts, and inspect outputs beyond aggregate
metrics. Dynamic activation scaling does not make the block-promotion policy
a current-input hardware selector. Offline transforms and sensitivities remain
separate from runtime control. QDQ improvements cannot establish target energy
or packed-kernel speedups.
