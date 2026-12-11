# Accurate Sum and Dot Product

- Citation key: `ogita2005accuratesumdot`.
- Authors: Takeshi Ogita; Siegfried M. Rump; Shin’ichi Oishi.
- Publication: SIAM Journal on Scientific Computing 26(6), 1955–1988, 2005.
- Sources: [DOI](https://doi.org/10.1137/030601818); [published author PDF](https://ogilab.w.waseda.jp/ogita/math/doc/2005_OgRuOi.pdf).
- Reviewed: 2026-12-11. **Focused primary reading**, Sections 2–3, Algorithm 3.1 and Theorem 3.4.

## Numerical foundation

TwoSum preserves both the rounded sum and its lost component. Theorem 3.4
covers gradual underflow under the stated arithmetic assumptions; Section 2
excludes overflow. This supports checking a residual without silently losing
a tiny operand even in a higher-precision diagnostic.

## Transfer boundary

The transformation is classical supporting mathematics, not a new inference
controller. A diagnostic implementation does not justify adding an unpriced
FP64 unit to hardware. Custom arithmetic and flush-to-zero require separate
contracts. Compensated dot-product algorithms and timing results were not
audited or reproduced here.
