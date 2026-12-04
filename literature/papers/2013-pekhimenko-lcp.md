# Linearly Compressed Pages: A Low-Complexity, Low-Latency Main Memory Compression Framework

- Citation key: `pekhimenko2013lcp`.
- Authors: Gennady Pekhimenko; Vivek Seshadri; Yoongu Kim; Hongyi Xin; Onur Mutlu; Phillip B. Gibbons; Michael A. Kozuch; Todd C. Mowry.
- Publication: MICRO-46, 2013.
- Source: [primary paper](https://www.cs.toronto.edu/~pekhimenko/Papers/LCP.pdf).
- Reviewed: 2026-12-04. Status: **full-text focused reading**.
- Reading focus: Sections 3, 4.2, 4.5–4.6 and 6.

## Mechanism and relevance

LCP gives compressed lines uniform-size base slots, separate exception storage,
indexes and validity metadata. This makes compressed addresses simple while
retaining incompressible data. A metadata cache avoids repeated backing-memory
lookups. Compression-state changes can exhaust exception space; page migration
or recompression handles overflow.

Fixed compressed slots, exception pools and cached descriptors are therefore
established architecture ideas, not novel merely when applied to a tensor.
An accumulator-specific approach must justify its exact arithmetic, update
protocol, banking and bounded fallback against this baseline.

## Evidence and limits

Evaluation uses CPU/server simulation and modeled energy, including McPAT,
CACTI and synthesis-based components; it is not measured accelerator silicon.
The evaluated metadata cache is 32 KiB. Its hit rate, overflow frequency and
latencies do not transfer to a different tensor working set. Partial exception
words and a particular FP32 feedback recurrence require separate implementation
and cost checks.
