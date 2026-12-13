# OddDot: Formally Verified, Correctly Rounded Dot Products under Round-to-Odd

- Citation key: `park2026odddot`.
- Authors/inventors: Sehyeok Park; Tung-Che Chang; Jay P. Lim; Santosh Nagarakatte.
- Publication: arXiv:2612.14038v1, manuscript dated 8 December 2026.
- Source: [primary technical text](https://arxiv.org/html/2612.14038v1).
- Reviewed: 2026-12-12, full-text focused reading: Introduction, Algorithm 3 with its explanation, and Section 6 evaluation setup; unreproduced.

## Mechanism and comparison boundary

Computes correctly rounded dot products using round-to-odd operations,
lossless extraction and residual processing. A sufficiently wider correctly
round-to-odd result can serve subsequent narrower rounding modes without the
usual double-rounding ambiguity. The paper reports a Lean formalization.

The extraction algorithm uses input scans, residual vectors and potentially
repeated passes. Its software comparison does not imply an inexpensive inline
systolic monitor. A sequential sum merely rounded to odd at every operation
is not automatically the correctly rounded dot product required by its reuse
claim. Proof artifacts and experiments were not independently checked. This
is a current exactness/oracle comparator, not evidence that our controller is
novel or that its cost is smaller.

## Assumptions refresh — 13 December 2026

Theorem15 uses `M=ceil(log2(2n+2))`, requires `2^(2M+2)u<=1` and excludes
pairwise-product underflow; `n` is dot length and `u` working unit roundoff.
Correct RO addition, multiplication, FMA and adjacent-value primitives are
explicit assumptions. The stated mechanized variant excludes QuickInfer;
that shortcut has a paper proof but was not yet mechanized. A scalar rounded
carrier neither implements this full reference nor reproduces an arbitrary
device's ordered intermediate roundings. Focused assumptions/Theorem15 reading;
proof artifacts and implementation remain unreproduced.
