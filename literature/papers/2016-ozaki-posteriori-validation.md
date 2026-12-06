# Error-free transformation of matrix multiplication with a posteriori validation

- Citation key: `ozaki2016posteriorivalidation`.
- Authors: Katsuhisa Ozaki; Takeshi Ogita; Shin’ichi Oishi.
- Publication: Numerical Linear Algebra with Applications23(5), 931–946, 2016; DOI10.1002/nla.2061.
- Source: [publisher abstract](https://onlinelibrary.wiley.com/doi/pdf/10.1002/nla.2061).
- Reviewed: 2026-12-06. **Publisher summary only**; full algorithm/proof unread.

## Mechanism and comparison

The summary describes error-free floating-point splitting with posterior validation through exceptional values. Under the proposed algorithm's conditions, overflow signals failure; its absence certifies exactness of the relevant transformation. This is a specialized numerical construction, not a general rule that exception-free arithmetic is exact.

Posterior validation of split matrix computations is established. The inspected summary does not establish an inexpensive residual-norm inference guard. Its exception semantics cannot be transferred to integer matrix engines or nonstandard accumulation without checking the complete algorithm and device behavior. Use it as a prior-art pointer, not as evidence that our specific proposed hardware contract is covered or novel.
