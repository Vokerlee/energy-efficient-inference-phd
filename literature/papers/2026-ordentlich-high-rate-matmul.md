# High-Rate Quantized Matrix Multiplication I

- Citation key: `ordentlich2026highrate`.
- Authors: Or Ordentlich; Yury Polyanskiy.
- Version: arXiv2601.17187v2, 13 May 2026; author-hosted manuscript.
- Source: [primary text](https://people.lids.mit.edu/yp/homepage/data/2026_quant_survey.pdf).
- Reading: full-text focused, Sections I.B and II.A–B, 2026-12-10; results unreproduced.

## Mechanism and comparison boundary

Defines quantized matrix multiplication with two rate-limited encoders, a decoder and shared randomness. It reviews worst-case expected distortion and Gaussian-input information-theoretic benchmarks, while distinguishing arbitrary vector encodings from practical scalar/microscaling formats.

Randomized quantized MatMul and adversarial error alignment have explicit prior theory. High-resolution approximations and expected distortion are not a current-block failure-probability certificate. Its generic two-encoder constraints must not be used to reject every controller with prepared receiver-weight information. Conversely, an LLM motivation does not make the mathematical results irrelevant to compute-bound networks. Source-noise heuristics, exact fixed-input laws, finite arithmetic and hardware cost remain different claims. The cited underlying lower-bound proofs were not independently audited.
