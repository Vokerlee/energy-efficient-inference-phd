# MobileNets Can Be Lossily Compressed: Neural Network Compression for Embedded Accelerators

- Citation key: `lim2022zfpe`.
- Authors: Se-Min Lim; Sang-Woo Jun.
- Publication: Electronics 2022, 11(6), 858.
- Source: [full text](https://www.mdpi.com/2079-9292/11/6/858), DOI `10.3390/electronics11060858`.
- Reviewed: 2026-12-04. Status: **full-text focused reading**.
- Reading focus: Sections 3–5: coding, output storage, implementation and evaluation.

## What it establishes

ZFPe compresses weights and live activations around an FPGA accelerator.
Four-value blocks share an exponent and undergo a transform. Fixed-budget
value coding replaces serial bit-plane coding; a flag chooses between two
retained significance ranges. This supports one FP32 value per cycle at
100 MHz. Section 3.2 explicitly drops the original error-bound mode.

## Relevance to our goals

A direct hardware precedent for activation compression, with burst arbitration
and output-stationary caching. Compare memory transactions and codec throughput,
not compression ratio alone.

## Limits and transfer conditions

This is lossy storage with simplified floating-point MACs, not bit-preserving
FP32 accumulator feedback. Its baseline post-training quantizer does not
represent every modern quantization method. Section 5.7 power comes from
Lattice Diamond estimation, not physical measurement. Scalar throughput does
not establish a 128-lane design's cost.

## Storage/transport refresh — 2026-12-08

Rechecked primary Sections4.1–4.3. The arbiter uses256-byte bursts and waits
until a read buffer can accept a complete burst. The codec's scalar output
rate is separate from compressed-block arrival. Section4.3 also combines
interleaved input batches with stationary partial sums and weight-column
layout to support reuse.

Compression ratio, issued memory requests and decoded operand rate are thus
distinct quantities already addressed in hardware. A row-alignment/stream
comparison must account for buffering, arbitration and repeated reads rather
than crediting each saved byte as a removed transaction. Neither burst
coalescing nor output-stationary reuse is a novelty claim. These published
rates and memory choices do not establish another accelerator's bandwidth.
