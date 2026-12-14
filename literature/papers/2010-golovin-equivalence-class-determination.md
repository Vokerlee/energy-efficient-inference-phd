# Near-Optimal Bayesian Active Learning with Noisy Observations

- Citation key: `golovin2010ec2`.
- Authors: Daniel Golovin; Andreas Krause; Debajyoti Ray.
- Publication: Advances in Neural Information Processing Systems 23, 2010.
- Sources: [proceedings record](https://proceedings.neurips.cc/paper_files/paper/2010/hash/1e6e0a04d20f50967c64dac2d639a577-Abstract.html); [author manuscript](https://las.inf.ethz.ch/files/golovin10near.pdf).
- Focused primary reading, 2026-12-14: Sections 2–3, ECD/EC² definitions and Theorem 3 statement; full approximation proof and experiments not audited or reproduced.

## Existing apparatus

ECD identifies an equivalence class of hypotheses rather than the exact
hypothesis. EC² selects tests using expected cross-class edge elimination per
cost. The declared prior and test-outcome model support its guarantee.
Claim-specific characterization is therefore an established acquisition problem.

## Transfer conditions

A numerical application must supply a justified hypothesis family, actual
observable tests and their physical costs. Scalar tests that share a matrix
probe cannot automatically be charged as separate probes. Test success does
not prove that the family contains the actual implementation. Compare
[HEC](2014-javdani-hyperedge-cutting.md) for overlapping acceptable decisions.
