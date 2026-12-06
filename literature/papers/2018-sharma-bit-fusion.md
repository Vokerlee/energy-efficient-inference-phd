# Bit Fusion: Bit-Level Dynamically Composable Architecture for Accelerating Deep Neural Networks

- Citation key: `sharma2018bitfusion`.
- Authors: Hardik Sharma; Jongse Park; Naveen Suda; Liangzhen Lai; Benson Chau; Joon Kyung Kim; Vikas Chandra; Hadi Esmaeilzadeh.
- Version/publication: ISCA 2018; arXiv:1712.01507v2, 30 May 2018.
- Source: [primary record](https://arxiv.org/abs/1712.01507v2); [full text](https://arxiv.org/html/1712.01507v2).
- Reviewed: 2026-12-06. Status: **full-text focused reading**.
- Reading focus: Sections II–IV, especially III-A–III-C and the Fusion-ISA precision configuration.

## Mechanism and comparison boundary

Small BitBricks support signed/unsigned operands through explicit extension.
Spatial shift-add composition builds wider products; temporal execution extends
the supported width further. The evaluated unit combines sixteen BitBricks
spatially through eight-bit operation, with wider operation using multiple
cycles. Input/weight memories and their access widths participate in the design.
Fusion-ISA supplies operand precision for instruction blocks.

This establishes arithmetic decomposition, configurable signedness, mixed
operand widths and memory-aware precision support. It is a required comparator
for a proposed extra activation bit or programmable correction in a matrix PE.
An integer identity or moving corrections before accumulation is insufficient
novelty. The examined precision configuration does not establish an autonomous
current-row range/outlier policy without prepared layer precision choices.

The paper uses RTL synthesis and cycle-level evaluation. Its reported gains
are neither measurements of our array nor evidence that a different sparse
metadata format has negligible decoding, storage or critical-path costs.
