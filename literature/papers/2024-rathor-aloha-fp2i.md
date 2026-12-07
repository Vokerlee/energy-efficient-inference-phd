# ALOHA-FP2I: Efficient Algorithms and Hardware for Multi-Mode Rounding of Floating Point to Integer

- Citation key: `rathor2024alohafp2i`.
- Author: Mahendra Rathor.
- Publication: ACM Transactions on Embedded Computing Systems24(1), article12; online2024-12-10, issue2025.
- Source: [publisher](https://doi.org/10.1145/3701560).
- Reviewed:2026-12-07. **Publisher-indexed text excerpts and primary Crossref metadata/abstract only**; direct full text/PDF retrieval failed. Focus: Section2, Section3 headings and indexed implementation tables. Results not reproduced.

## Mechanism and comparison boundary

Uses exponent/mantissa information to implement several floating-point-to-integer rounding modes, including nearest-even, and an integrated configurable design. FPGA implementation evaluates logic, delay and power; the abstract also describes compression-processor integration.

Rounding circuitry is established hardware. It does not supply an arbitrary-scale activation divider, live range observer, precision selector or retained query-carrier protocol. Its integral-valued floating-point result must not automatically be treated as our packed I8 payload. Indexed FPGA delays are neither target-chip cycles nor an energy estimate for128 parallel lanes. Compare the full normalization, rounding, saturation and packing path.

Exact exceptional-value behavior, output encoding and integration assumptions require full-text follow-up. No claim about the complete rounding circuit or our query equivalence is based on the unavailable appendices.
