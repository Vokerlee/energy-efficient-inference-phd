# Overflow-Driven Dynamic Precision Scaling Fixed-Point Multiply-Accumulator Unit

- Citation key: `fasolino2026overflowdps`.
- Authors: Andrea Fasolino; Rosalba Liguori; Luigi Di Benedetto; Alfredo Rubino; Gian Domenico Licciardo.
- Publication: IEEE Transactions on Very Large Scale Integration (VLSI) Systems34(6),1814–1822,June2026; published24April2026. DOI `10.1109/TVLSI.2026.3680254`.
- Source: [publisher](https://doi.org/10.1109/TVLSI.2026.3680254).
- Reviewed: 2026-11-23. Status: **publisher abstract and indexed introduction; full-text review pending**.
- Reading focus: Autonomous monitoring granularity, representation updates and stated implementation evidence; metadata checked through Crossref.

## What it establishes

Describes a hardware MAC monitor that observes carry/sign behavior and shifts the fixed-point representation to handle overflow and over-representation without a software controller. Reports FPGA and synthesized implementation results.

## Relevance to our goals

Existing autonomous per-accumulation control rules out novelty of merely moving an overflow detector into hardware.

## Limits and transfer conditions

The full algorithm and scope of its rounding-error statement require full-text review. Per-MAC behavior is not a demonstrated whole-array block-scale schedule or whole-network guarantee. Do not transfer reported power figures to another array or assume that every signed intermediate is exact.


## Focused primary-text refresh — 2026-12-07

Reading status: focused SectionsII-B andIII-A/Algorithm2 in the
[author manuscript](https://www.researchgate.net/publication/404178294_Overflow-Driven_Dynamic_Precision_Scaling_Fixed-Point_Multiply-Accumulator_Unit).
This advances the earlier abstract-only reading; full evaluation/figure audit
remains pending. Publisher and author-institution metadata agree.

The local monitor aligns partial products to retained shift state. Overflow
increments the shift and truncates a low bit; redundant sign information can
reduce it. Exact accumulation is therefore conditional, not universal.

SectionII-B/TableII also describes a slower shared-exponent loop at block
boundaries, including hysteresis, alongside per-MAC control. Its tensor-scaling
example uses calibrated fixed scales. Hierarchical autonomous control is thus
already discussed; neither moving control into hardware nor combining fast and
slow loops is sufficient novelty. Distinguish this rounding-based response from
a pre-execution certificate preserving one encoded operator. Runtime counters,
source buffering and whole-array scheduling still require concrete comparison.
