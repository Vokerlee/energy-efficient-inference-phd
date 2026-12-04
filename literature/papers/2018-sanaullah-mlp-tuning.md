# Application Aware Tuning of Reconfigurable Multi-Layer Perceptron Architectures

- Citation key: `sanaullah2018mlptuning`.
- Authors: Ahmed Sanaullah; Chen Yang; Yuri Alexeev; Kazutomo Yoshii; Martin C. Herbordt.
- Version/publication: IEEE High Performance Extreme Computing Conference (HPEC), 2018; author-hosted nine-page PDF.
- Source: [primary full text](https://www.bu.edu/caadlab/HPEC18e.pdf).
- Reviewed: 2026-12-05. Status: **full-text focused reading**.
- Reading focus: Section III-C(3–7) and III-D/E: buffering, current maxima and coupled interface widths.

## Mechanism and comparison boundary

The FPGA pipeline collects current output maxima while accumulating results,
then reads stored32-bit results for ReLU and truncating requantization. Separate
input/output banks retain adjacent layers; leading-bit logic selects the shift.
Interface widths couple buffering, arithmetic and range-search critical paths.

This establishes live hardware range acquisition plus deferred conversion and
buffer sizing as existing practice. Its truncation/ReLU semantics differ from
signed FP32 nearest-even queries. It does not show compact query-preserving
producer cells or eliminate their metadata/readiness costs. FPGA application
latencies do not establish energy for a different matrix accelerator.
