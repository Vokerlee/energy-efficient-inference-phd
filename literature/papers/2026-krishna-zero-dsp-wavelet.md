# A zero-DSP wavelet preprocessing integration for resource-constrained INT8 CNNs on edge FPGAs

- Citation key: `krishna2026zerodspwavelet`.
- Authors: Chandolu Yadu Vamsi Krishna; V. Ramesh Kumar.
- Publication: Integration, article102932; online10November2026; DOI10.1016/j.vlsi.2026.102932.
- Source: [primary source](https://www.sciencedirect.com/science/article/pii/S0167926026002877).
- Reviewed:2026-12-04. Publisher abstract, introduction, highlights and section/result snippets read; full methods unavailable. Not a complete full-text review.

## Mechanism and comparison boundary

A shift/add-only DBWFB2-9/7 LL frontend reduces128x128 grayscale input to64x64 before an INT8 CNN on Zynq-7000. It is an input preprocessing/downsampling path, not intermediate coefficient row elision with an inverse or autonomous runtime precision selection.

The same-flow AvgPool comparator has better Board500 accuracy and fewer LUTs; multiplier-free wavelets are not automatically preferable. The8mW figure is a Vivado post-route estimate for the preprocessing hierarchy, not measured board energy. Hardware-equivalent software replay matches the3200 hardware predictions. This is useful evidence for charging frontend cost, strong simple baselines and arithmetic fidelity, without extrapolating its four-class task to generative models.
