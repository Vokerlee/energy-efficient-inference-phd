# Pruning vs Quantization: Which is Better?

- Citation key: `kuzmin2023pruningquantization`.
- Authors: Andrey Kuzmin; Markus Nagel; Mart van Baalen; Arash Behboodi; Tijmen Blankevoort.
- Publication: NeurIPS2023.
- Source: [primary proceedings PDF](https://papers.neurips.cc/paper_files/paper/2023/file/c48bc80aa5d3cbbdd712d1cc107b8319-Paper-Conference.pdf).
- Code: [authors' repository](https://github.com/Qualcomm-AI-research/pruning-vs-quantization).
- Reviewed:2026-12-04. Focused primary full text: Sections2–3 and6, plus the combination paragraph and Figure5.

## Mechanism and comparison boundary

Compares magnitude pruning and symmetric uniform quantization through distributional error, layer comparisons and model experiments. The main comparisons concern weights and match ideal compression ratios; initial estimates omit sparsity-mask cost. Mild combined pruning can help in a reported experiment, with the same mask-cost qualification.

This establishes error/SNR comparison and studying both techniques together as prior work. Its distributional findings do not establish which live activation action is best for another input, error budget or array. Likewise, source MSE alone does not determine final quality, and ideal compression does not price sparse indexing, scheduling or buffering. No experiments were reproduced. Use matched numerical references and actual hardware-compatible costs before transferring the ranking.
