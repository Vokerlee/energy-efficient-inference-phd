# Frequency-Domain Dynamic Pruning for Convolutional Neural Networks

- Citation key: `liu2018frequencypruning`.
- Authors: Liu, Zhenhua; Xu, Jizheng; Peng, Xiulian; Xiong, Ruiqin.
- Source: [primary text](https://proceedings.neurips.cc/paper_files/paper/2018/file/a9a6653e48976138166de32772b1bf40-Paper.pdf).
- Reviewed: 2026-12-10. **Focused primary reading**: Sections 2.1–2.4, especially mask update (5) and training phases. No reproduction.

## Mechanism and research boundary

The method transforms unfolded convolution patches and kernels with an
orthonormal DCT. Their inner product is preserved before pruning. Spectral
weight masks can remove and restore coefficients during training; band-dependent
allocation changes their thresholds.

Here dynamic means changing masks during optimization, rather than a live
activation-driven inference decision. Also distinguish patch-basis DCT products
from overlap-save FFT convolution: they have different dimensions and reuse.
This work is a close control for transformed-domain pruning, not proof that
all online policies are covered. Conversely, merely replacing prepared masks
with current-input decisions does not establish a useful contribution without
quality, legal grouping, observer and execution costs.
