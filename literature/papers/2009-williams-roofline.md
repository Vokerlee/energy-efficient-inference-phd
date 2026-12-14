# Roofline: An Insightful Visual Performance Model for Multicore Architectures

- Citation key: `williams2009roofline`.
- Authors: Williams, Samuel; Waterman, Andrew; Patterson, David.
- Publication: Communications of the ACM, 2009.
- Source: [paper](https://doi.org/10.1145/1498765.1498785); [full text reviewed](https://aiichironakano.github.io/cs596/Williams-Roofline-CACM09.pdf).
- Reviewed: 2026-11-08. Status: **full-text focused reading**.
- Reading focus: Operational intensity, ceilings, and bottleneck interpretation.
- Evidence: Analytical performance model; multicore measurements.

## What it establishes

Relates attainable arithmetic throughput to compute capability and sustainable memory bandwidth. Its operational intensity counts bytes crossing a specified memory boundary, rather than tensor size alone.

## Relevance to our goals

Provides the starting test for selecting compute-bound inference configurations and identifying bottleneck changes after optimization.

## Limits and transfer conditions

A throughput ceiling does not identify energy contributors. Hardware utilization and additional execution limits still require measurement; the original CPU examples do not calibrate a modern accelerator.

## Materialization-boundary refresh — 14 December 2026

Revisited the boundary definition, sustainable bandwidth discussion and basic
ceiling on journal pages 66–67 of the linked primary PDF; no experiments
reproduced. The original boundary is cache-to-DRAM, not every internal link.

Quantization after a raw-source boundary does not itself reduce bytes crossing
that boundary. Keep raw-source, encoded-argument, native-operand and return
traffic separate. Sustainable ingress, conversion and startup can constrain
realization of a smaller native issue count. A maximum of resource times is a
bound under overlap; adding stage times describes a different schedule. Neither
form by itself supplies device energy or a legal accelerator schedule.
