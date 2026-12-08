# Adaptive Energy—Accuracy Trade-Offs in Configurable MAC Architectures for AI Acceleration

- Citation key: `alnuayri2026configurable`.
- Authors: Turki Alnuayri; Ibrahim Haddadi.
- Publication: 9 March 2026.
- Source: [primary text](https://www.mdpi.com/2079-9292/15/5/1129).
- Reviewed: 2026-12-08. **Full-text focused reading, Sections 2.1, 3.1–3.2, 4.1–4.4 and 5. Results not reproduced.**

## Mechanism and comparison boundary

Uses a fixed Q1.15 interface with selectable suppression of low-significance
multiplier logic; accumulation remains exact for the resulting products. The
controller selects a mode from sensed energy availability. This is runtime
arithmetic adaptation, rather than a live activation-error or outlier selector.

## Evidence and transfer limits

Reports 90 nm ASIC synthesis and FPGA evaluation. Random switching activity and
MAC-count energy aggregation do not calibrate memory, buses or a complete new
accelerator. The stated common 2.66 ns clock is shorter than the reported
2.88 ns moderate-mode delay; timing feasibility needs clarification before
transferring the zero-stall switching claim.

An energy-availability constraint also does not by itself certify network
accuracy. Prepared mode costs, decision interval and the number of operations
within that interval must have consistent units. Fixed operand widths do not
exclude internal energy adaptation, but do not imply reduced input traffic.
