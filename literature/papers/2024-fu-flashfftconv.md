# FlashFFTConv: Efficient Convolutions for Long Sequences with Tensor Cores

- Citation key: `fu2024flashfftconv`.
- Authors: Fu, Daniel Y.; Kumbong, Hermann; Nguyen, Eric; Ré, Christopher.
- Source: [primary text](https://proceedings.iclr.cc/paper_files/paper/2024/file/281190d87732639e63bc19dedd7d711b-Paper-Conference.pdf).
- Reviewed: 2026-12-10. **Focused primary reading**: Published ICLR 2024 paper, Sections 3.1–3.3; corresponding arXiv v1 methodology inspected. No implementation reproduced.

## Mechanism and research boundary

Monarch factorizations express FFT stages through matrix products. Fusion,
recomputation, real-input symmetry and padding specialization reduce movement.
The decomposition order trades matrix utilization against intermediate storage;
the paper supplies a compute/I/O cost model rather than optimizing operation
count alone. Frequency-sparse and shorter-filter variants skip suitable blocks
of the factorization.

FFT-to-matmul mapping, frequency sparsity and fusion are established controls.
Long sequence filters differ from short, channel-mixing image convolutions.
A native array with different K/N and fixed ports needs its own paid mapping;
GPU speedups do not determine that mapping or its energy. The reviewed sections
do not establish calibration-free per-input precision control with a deterministic
local error budget.
