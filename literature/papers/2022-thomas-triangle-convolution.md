# A CNN Hardware Accelerator Using Triangle-based Convolution

- Citation key: `thomas2022triangle`.
- Authors: Amal Thomas K; Soumyajit Poddar; Hemanta Kumar Mondal.
- Publication: ACM JETC18(4),Article78:1–23,2022; DOI10.1145/3544975.
- Primary source: [paper](https://doi.org/10.1145/3544975).
- Reviewed: 2026-12-01. Reading status: **Primary publisher-indexed Sections3–5 and6.1–6.3; direct full-text fetch returned403**.

## Contribution and comparison boundary

The accelerator compares ordered feature/weight triples using Boolean
relations and dispatches them to lower- or higher-accuracy multipliers.
It includes line buffers, caches, DMA, a scheduler and disabled unused
multipliers. Runtime input-dependent approximate/exact hardware selection
is therefore already implemented, rather than only a software proposal.

The plane comparison is a heuristic for approximation suitability, not a
certified output-error bound. Its spatial geometry and approximate
multipliers differ from exact fixed-code fast filtering on an unchanged
matrix interface. A new live range/algorithm policy needs a specific
comparison beyond the word adaptive.

The inspected evaluation describes FPGA and ASIC-tool flows. Early FPGA
power uses vectorless activity, and the ASIC buffer description substitutes
register storage for SRAM. These conditions matter before transferring
power figures to large on-chip banked memories. Full numerical/result
validation was not reproduced here.
