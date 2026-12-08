# QUINN: Quantized Inference and Dataflow Characterization for Neural Networks on RISC-V Near-Memory Architectures

- Citation key: `petrolo2026quinn`.
- Authors: Vincenzo Petrolo; Flavia Guella; Guido Masera; Maurizio Martina.
- Publication: Computers 15(10), 667, 1 October 2026.
- Source: [publisher full text](https://www.mdpi.com/2073-431X/15/10/667); [DOI](https://doi.org/10.3390/computers15100667).
- Reviewed: 2026-12-08. Status: **full-text focused reading**, Sections 3.2–4.3, 5.4–5.6 and 6.

## Mechanism and relevance

QUINN implements quantized ONNX kernels for programmable near-memory RISC-V
vector units. Explicit DMA populates local vector storage. Alternative loop
orders retain inputs, weights or outputs; additional operand reuse can require
partial-output spills. Its roofline includes the arithmetic mix, while measured
cache-line traffic exposes costs hidden by MAC throughput alone.

This is a comparator for joint memory/compute evaluation and portable integer
operator semantics. Weight loading, output retention and non-MAC work must be
priced together; increased throughput does not establish lower traffic.

## Boundaries

The evaluation uses an FPGA-emulated platform and cold-cache operator tests.
It does not establish our matrix-interface costs, autonomous current-range
selection, Winograd quantization or complete generative-model quality. Kernel
sources and raw data are available on request. The authors leave cross-operator
cache effects and complete deployment for future work. These are comparison
boundaries, not proof of novelty elsewhere.
