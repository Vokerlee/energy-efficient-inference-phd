# A None-Sparse Inference Accelerator that Distills and Reuses the Computation Redundancy in CNNs

- Citation key: `wang2019cavoluche`.
- Authors: Ying Wang; Shengwen Liang; Huawei Li; Xiaowei Li.
- Publication: DAC 2019, article 202, pp. 1–6; DOI `10.1145/3316781.3317749`.
- Sources: [publisher abstract](https://doi.org/10.1145/3316781.3317749), [indexed paper copy](https://picture.iczhiku.com/resource/ieee/WhKGDLEqQfuiANnn.pdf).
- Screened: 2026-12-07. **Publisher-abstract screening**; indexed technical excerpts were inspected, but the complete PDF could not be opened. No implementation reproduced.

## Mechanism and comparison boundary

Cavoluche combines an offline weight-pattern analyzer with preprocessing of
runtime activations. Intermediate results are cached in P2 banks for reuse
by convolution and fully connected computations. It targets repeated nonzero
patterns, not only zeros.

This is hardware prior for storing and indexing reusable intermediate results.
An implementation of activation-pattern caching is not automatically new.
Separate offline pattern preparation, live data processing, cache traffic and
the intended workload before comparing algorithms.

The abstract does not establish a calibration-free current-bit-plane policy,
the cost of a one-entry in-flight implementation, or its absence. Detailed
allocation, lifetime and pipeline comparisons require the full paper.
