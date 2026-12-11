# Neural Dimensional Analysis: Foundations of Dimensionless and Scale-Consistent Computation

- Citation key: kim2026neuraldimensional.
- Authors: Bum Jun Kim; Makoto Kawano; Yusuke Iwasawa; Yutaka Matsuo.
- Version: arXiv:2610.17969v1, 13 October 2026; preprint.
- Source: [primary text](https://arxiv.org/html/2610.17969v1).
- Reviewed: 2026-12-11, focused Section 5.5, Appendix E.7, E.8 through Lemma 1, and G.9; remaining proofs and experiments unaudited.

## Mechanism and comparison boundary

Theorem 6 separates radial rejection from tangential displacement under ideal
zero-floor normalization. Corollary 5 and shared-scale bounds retain nonclipping,
nonzero-domain and Lipschitz assumptions. Section 5.5 distinguishes per-token
and shared tensor scales in residual-stream PTQ.

Generic scale-invariant error geometry is therefore established prior art.
The architecture and training study does not supply our paid runtime selector
or a finite-device certificate. Fixed positive epsilon, gains, biases and raw
residual consumers require matched contracts; a zero-floor identity alone
cannot justify them.
