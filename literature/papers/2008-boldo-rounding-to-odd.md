# Emulation of a FMA and Correctly Rounded Sums: Proved Algorithms Using Rounding to Odd

- Citation key: `boldo2008roundingodd`.
- Authors: Sylvie Boldo; Guillaume Melquiond.
- Publication: IEEE Transactions on Computers57(4),462–471,2008; DOI10.1109/TC.2007.70819.
- Sources: [author manuscript](https://guillaume.melquiond.fr/doc/08-tc.pdf); [author bibliography](https://guillaume.melquiond.fr/biblio.html).
- Reviewed: 2026-12-06. Status: **focused primary-text reading**, §III.A–C and Theorem3; later FMA/summation algorithms not audited. The manuscript's placeholder running header is not its publication date.

## Mechanism and comparison boundary

Round-to-odd preserves exact values and forces an odd low bit on inexact
intermediates. The paper proves safe final rounding under explicit precision
and exponent conditions, and describes truncation plus sticky-bit hardware.
This is established arithmetic, not a new inference optimization.

It supports checking a compact carrier against downstream rounding boundaries.
It does not establish our carrier width, nonuniform codebook thresholds,
activation-range policy, physical traffic, energy or complete-network quality.
Those require separate proofs and measurements. A narrow query-preserving
carrier does not recover the original activation for arbitrary consumers.

## Focus refresh — 13 December 2026

Theorem3 also requires the intermediate minimum quantum to be sufficiently
fine: its exponent parameters satisfy `E_extended >= E_target + 2`, alongside
at least two extra precision bits. The manuscript explicitly handles underflow
and binade boundaries. This is a sufficient standard-rounding construction,
not a minimum-bit retained state for a restricted family of future rescalings.
Only SectionIII/theorem context was refreshed; later algorithms remain unaudited.

## Direct late-addition prior — 14 December 2026

Section IV-B Lemma 1, `AddOddEven`, also preserves a rounded sum when its
small real addend is rounded to odd. Its stated conditions include a bound
relating five times the odd-rounded addend to the larger operand, and a
normal-range condition for that operand. The local proof outline relates
this result to Theorem 3 and a virtual extended format.

This is a direct prior for a retained intermediate used before a later
addition. Fixed absolute grids, bounded future gains and common quantization
actions need explicit comparison with these premises. Generic late-addition
preservation is not a new contribution. Reading was limited to this lemma
and its local proof outline; the complete FMA algorithm and Coq proof were
not reproduced.
