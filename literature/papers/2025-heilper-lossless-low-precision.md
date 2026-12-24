# Lossless Compression of Neural Network Components: Weights, Checkpoints, and K/V Caches in Low-Precision Formats

- Citation key `heilper2025lossless`.
- Anat Heilper and Doron Singer. [Primary preprint](https://arxiv.org/html/2508.19263v1), 2025.
- Reading scope. Abstract and Section 4.4 on packing and entropy coding of FP4 tensors. No reproduction of compression ratios.

## Role

Rearranging parts of several four-bit elements into bytes did not produce useful compression in the reported test. A nominally small alphabet is no guarantee that a byte entropy coder will gain space.

The [record code](../../notes/core/when-four-bits-can-include-the-scales.pdf) instead relies on identifying both signs of zero and bounding admissible scale tuples. The numerical and bitwise fidelity requirements differ. The earlier negative result is an appropriate control against assuming a biased payload.
