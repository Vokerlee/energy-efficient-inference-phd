# Randomized algorithms for estimating the trace of an implicit symmetric positive semi-definite matrix

- Citation key: `avron2011randomizedtrace`.
- Authors: Haim Avron; Sivan Toledo.
- Publication: Journal of the ACM 58(2), Article 8, 2011; DOI 10.1145/1944345.1944349.
- Source: [author-hosted primary paper](https://www.cs.tau.ac.il/~stoledo/Bib/Pubs/randomized-trace.pdf).
- Reviewed: 2026-12-11. Focused reading: Sections 2–4 and Theorem 7.1/proof; complete remaining proofs and experiments not reproduced.
- Refreshed: 2026-12-11, Section 2, Lemma 2.1 and its symmetric-matrix variance discussion; no numerical reproduction.

## Mechanism and comparison boundary

Studies unbiased randomized trace estimators and sample counts for relative
error with stated confidence. Rademacher probing needs explicit distribution
and independence assumptions; the Hutchinson identity and variance alone
are not a deterministic upper certificate. Stronger later methods include
the already-reviewed [Hutch++](2021-meyer-hutchplusplus.md).

This is foundational prior for estimating a fixed Jacobian's weighted energy.
A neural sensitivity application still needs the actual error covariance,
simultaneous validity when selecting modes, numerical probe errors and a
justified linearization domain. A small calibration experiment does not
automatically provide a per-input or whole-network guarantee. No runtime
precision controller or target-chip energy result is established here.

For symmetric Rademacher quadratic forms, Lemma 2.1 removes diagonal-square
mass from the variance. In particular a diagonal matrix has no estimator
variance, despite nonzero mean. This cancellation is established prior;
discarding the corresponding signed fourth-moment contribution can make a
bound much looser. A grouped quantizer-specific approximation still needs
its own law, conservative metadata and cost analysis. The trace estimator
is not itself a runtime activation controller.
