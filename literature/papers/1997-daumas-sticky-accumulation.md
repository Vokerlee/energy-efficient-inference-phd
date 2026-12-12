# Validated Roundings of Dot Products by Sticky Accumulation

- Citation key: `daumas1997sticky`.
- Authors/inventors: Marc Daumas; David W. Matula.
- Publication: IEEE Transactions on Computers46(5),623–629,1997; DOI10.1109/12.589241.
- Source: [primary technical text](https://www.academia.edu/3472158/Validated_Roundings_of_Dot_Products_by_Sticky_Accumulation).
- Reviewed: 2026-12-12, focused author-uploaded primary paper extraction, Sections 2–3; formula glyphs and full proofs not independently audited; unreproduced.

## Mechanism and comparison boundary

Describes validated dot products using sign-segregated or sticky accumulation,
with final accuracy flags. Sticky accumulation delays normalization; the
scheme distinguishes faithful rounding from correct IEEE rounding and uses an
extended accumulator. Catastrophic cancellation triggers a reliability warning.

This is concrete precedent for arithmetic-generated accuracy information.
The inspected construction is not a cheap certificate for our existing
low-precision array. Accumulator width, normalization, flags and fallback must
be priced; neither network accuracy nor target-chip energy was reproduced.
