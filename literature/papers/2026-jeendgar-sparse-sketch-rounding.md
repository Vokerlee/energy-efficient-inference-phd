# On the Robustness of Sparse Randomized Sketching to FP16 Rounding on GPUs

- Citation key: `jeendgar2026sparsesketchrounding`.
- Authors: Jeendgar, Aryaman; Flint, Clément; Anzt, Hartwig.
- Version: arXiv2606.20195v2,2026.
- Source: [primary text](https://arxiv.org/html/2606.20195v2).
- Reviewed:2026-12-01. Focused full-text reading,SectionsII-A andIV-B–IV-C; no reproduction.

Studies sparse randomized projections with lower-precision accumulation.
Independent random signs can cancel conversion-error cross terms under
stated assumptions. The same argument does not bound dependent errors in
running rounded sums. CountSketch coherence/collisions also restrict
geometric preservation. This is a comparator for numerical observers and
low-precision statistics: unbiased conversion or a small average error does
not certify an adaptive precision decision. GPU kernel gains require
specific scatter/atomic implementations and do not establish energy on a
systolic accelerator. Complete observer cost and range failures must be
included in any transfer.
