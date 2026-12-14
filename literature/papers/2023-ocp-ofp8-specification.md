# OCP 8-bit Floating Point Specification, revision 1.0

- Citation key: `ocp2023ofp8spec`.
- Organization: Open Compute Project; approved 20 June 2023.
- [Official revision inspected](https://www.opencompute.org/documents/ocp-8-bit-floating-point-specification-ofp8-revision-1-0-2023-12-01-pdf-1/).
- Focused reading, 14 December 2026: title/version, Section 5.1, Tables 1–2,
  Section 5.2.1 and Table 3. No implementation reproduced. This review does
  not identify revision 1.0 as the latest specification.

## Encoding and conversion are separate contracts

E4M3 and E5M2 define finite grids, extrema, zeros and nonfinite encodings.
Conversion additionally specifies nearest-even rounding and saturating versus
non-saturating overflow handling. These choices constrain any claim that a
scale change preserves numerical results.

The document specifies interchange and conversion behavior, not a matrix
unit's reduction tree, accumulator precision, programming cost or energy.
An extra operand-FTZ model therefore needs its own declared semantics; it
cannot be inferred from these format tables. Existing MX layout and scale
reviews remain complementary.
