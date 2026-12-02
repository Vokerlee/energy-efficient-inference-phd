# Characterizing and Demystifying the Implicit Convolution Algorithm on Commercial Matrix-Multiplication Accelerators

- Citation key: `zhou2021implicitconv`.
- Authors: Yangjie Zhou; Mengtian Yang; Cong Guo; Jingwen Leng; Yun Liang; Quan Chen; Minyi Guo; Yuhao Zhu.
- Publication: 2021.
- Source: [paper](https://arxiv.org/abs/2110.03901v1); [reviewed text](https://arxiv.org/html/2110.03901v1).
- Reviewed: 2026-12-02. Status: **full-text focused reading**.
- Reading focus: Refreshed §§III–IV, especially independent SRAM ports, address skew, wide words and multi-tile computation; original evaluation scope retained.

## What it establishes

Describes a channel-first implicit lowering algorithm and its mapping to GEMM accelerators. Evaluates convolution variants and argues, through measurements, that related behavior is present in commercial implementations.

HWC storage reads the channels of one spatial position as a wide word.
Reordering the lowered reduction permits deterministic PE destinations rather
than arbitrary window-element routing through a large crossbar. Input elements
are still read repeatedly for overlapping windows; implicit lowering avoids
materializing the expanded matrix, not all reuse traffic.

For few input channels, §IV-B packs several spatial-tap contributions into the
array reduction. This improves utilization by duplicating input data in vector
memory. Word width, address generation and workspace therefore matter as well
as logical channel count. The paper studies wide-word/batch reuse separately.

## Relevance to our goals

A strong implicit-lowering baseline; small spatial kernels do not inherently require issuing one short input-channel window at a time.

## Limits and transfer conditions

The commercial-algorithm attribution is an inference, not access to proprietary RTL. Low overhead in the evaluated systems is not zero-cost addressing, universal utilization, or a target-chip energy measurement. Its rearranged accumulation order also needs a declared numerical reference.

Compare alternative convolution transforms against this packed implicit
baseline, including its duplicated workspace, rather than assuming that a
small spatial kernel necessarily leaves most multiplier inputs unused.


## Port and layout contract

The modeled TPU-v2 memory has128independent single-read/write-port arrays,
fixed PE-row destinations and eight elements per word. Address timing is
skewed rather than repeatedly changing the physical tensor layout. The
paper warns that physical skew/restore can burden pooling and normalization.
Thus independent bank addresses do not imply arbitrary lane routing or
free concurrent reads/writes. A rotated-layout experiment needs its own
routing and non-GEMM-consumer costs.
