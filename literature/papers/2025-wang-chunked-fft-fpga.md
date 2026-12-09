# Enabling Long FFT Convolutions on Memory-Constrained FPGAs via Chunking

- Citation key: `wang2025chunkfft`.
- Authors: Wang, Peter; Gupta, Neelesh; Prasanna, Viktor K..
- Source: [primary text](https://arxiv.org/html/2601.06065v1).
- Reviewed: 2026-12-10. **Focused primary reading**: Sections II-C–IV; v1. The 2601 identifier is not used to override the primary submission date. No reproduction.

## Mechanism and research boundary

A radix-2 FPGA kernel operates on bounded chunks. Host-side partitioning
of both input and filter forms chunk pairs, followed by overlap-add assembly.
The preliminary timing study separates transfers, kernel work and CPU processing.

This is a constrained-memory long-filter comparator. Chunking does not remove
the number of input/filter pairs; compare it to prepared frequency filters,
partitioned convolution and a complete schedule before inferring efficiency.
Neither the platform memory figure nor kernel/transfer timing determines the
energy or bank behavior of our array. The reviewed implementation supplies no
current-input quantization controller or proof of a whole-model inference gain.
