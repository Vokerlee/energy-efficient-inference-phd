# A Theory of Nonsubtractive Dither

- Citation key: `wannamaker2000nonsubtractive`.
- Authors: Robert A. Wannamaker; Stanley P. Lipshitz; John Vanderkooy; J. Nelson Wright.
- Publication: IEEE Transactions on Signal Processing 48(2), 499–516, 2000; DOI 10.1109/78.823976.
- Source: [author-hosted manuscript](https://www.robertwannamaker.com/writings/ieee.pdf).
- Reviewed: 2026-12-11. Focused reading: manuscript Section 2.2, Section 3.2–3.3 and Section 4/Theorem 8, including digital step-edge discussion. Journal publisher access challenged; full journal revision and experiments not audited.

## Mechanism and comparison boundary

Distinguishes input-independent error moments from statistical independence.
Under its analog assumptions, triangular nonsubtractive dither makes mean
error zero and second moment constant at one quarter of squared step size.
Higher moments remain input-dependent. Digital requantization receives a
separate treatment, including endpoint conventions and possible mean offsets.

Input-independent variance without subtracting receiver-side dither is
therefore established prior. It is not automatically a valid finite RNG,
bounded-codebook or saturation contract for neural hardware. More injected
noise can damage exact zeros and sparsity; RNG, range headroom and dataflow
costs need evaluation. Do not equate constant variance with an independent
or conditionally fresh noise law.
