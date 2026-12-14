# Throughput-Distortion Computation Of Generic Matrix Multiplication: Toward A Computation Channel For Digital Signal Processing Systems

- Citation key: `anastasia2012computationchannel`.
- Davide Anastasia; Yiannis Andreopoulos.
- IEEE Transactions on Signal Processing 60, 2012; DOI: `10.1109/TSP.2011.2176337`.
- [Accepted author text](https://arxiv.org/pdf/1110.5765v1), submitted 2011.
- Reviewed 14 December 2026: Sections 3.A–3.C, 4.A/4.C–4.D and 5 opening. Extracted equations are partly corrupted; full proofs and experiments not audited.

## Existing general framework

The method gathers block extrema during reordering, quantizes adaptively and
packs several computations into floating-point arithmetic. Throughput and
distortion are jointly controlled. This is prior for the general concept,
including live input statistics.

The noise model assumes iid sources/quantization noise and uses measured
representation noise. It is not a deterministic native-word certificate.
Mixed operand/accumulator widths, output decoding and memory service need
explicit conditions before transfer. Published speedups were not reproduced.
