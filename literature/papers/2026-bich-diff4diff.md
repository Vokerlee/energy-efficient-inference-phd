# Diff4Diff: Differential Activation Quantization for Diffusion Transformers

- Citation key: `bich2026diff4diff`.
- Authors: Philippe Bich; Chiara Boretti; Hyun-Min Chang; Lukas Cavigelli; Lorenz K Muller.
- Version: arXiv2611.36272v1,26November2026; preprint.
- Source: [primary text](https://arxiv.org/html/2611.36272v1).
- Reviewed: 2026-12-06. Status: **focused primary reading**, §§2–3.5 and AppendicesB,G,H,J; full proofs and reported benchmarks not reproduced.

## Mechanism and comparison boundary

D4D replaces matched CFG branch inputs by their mean and difference before
activation quantization, projects both with shared weights, then reconstructs
the branches before nonlinear operations. The fixed transform needs no fitted
statistics; the host quantizers retain their calibration. Fused GPU kernels
avoid separate transform passes and extra matrix products.

Thus calibration-free branch-coordinate conversion already exists. It applies
to aligned conditional/unconditional token pairs, not single-branch guidance.
Its local noise model does not guarantee end-to-end gain. GPU overhead does not
establish systolic-array ports, synchronization, buffer cost or target energy.
A new online policy must improve a concrete limitation rather than reintroduce
this fixed mean–difference transform as a novel idea.

## Focused refresh — 2026-12-09

Appendix A.3 explicitly models correlated branch-rounding errors; its
same-grid Gaussian correction is analytical, not a runtime rounding policy.
Appendix A.4 separately includes the similarity of downstream branch Jacobians.
Local guided-projection improvement therefore does not automatically survive
the remaining nonlinear denoiser. Full-vector code agreement is another
objective: scalar covariance, activation error, physical reuse and task quality
must be compared separately. Neither correlation nor mean–delta coding is an
unresearched principle.
