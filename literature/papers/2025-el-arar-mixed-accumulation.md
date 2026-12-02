# Mixed precision accumulation for neural network inference guided by componentwise forward error analysis

- Citation key: `elarar2025mixedaccumulation`.
- Authors: El-Mehdi El Arar and Silviu-Ioan Filip and Theo Mary and Elisa Riccietti.
- Version: arXiv:2503.15568v2, revised 2025-12-02.
- Source: [primary full text](https://arxiv.org/html/2503.15568v2).
- Reviewed: 2026-12-02. Full-text focused reading of Sections 2–5, especially 3.2–3.3 and Remarks 3.1–3.2. No implementation reproduced.

## Mechanism, evidence and comparison boundary

Computes each layer in low precision, then recomputes selected components with
higher accumulation precision. The practical condition estimate replaces the
expensive numerator |W||h| by a constant absorbed into a tuned threshold;
it is not the exact theoretical condition number. The same quantized weights
serve both passes.

Experiments use QAT-prepared FP8 weights, FP8/FP16 accumulation and small
ReLU/tanh multilayer perceptrons on MNIST/Fashion-MNIST. The cost model counts
inner products, assumes a low/high cost ratio of one half, and requires the
recomputed fraction below one half for a benefit. It does not establish a
fixed-width-array schedule or measured chip energy.

This is direct algorithmic prior art for output-aware online refinement.
Changing activation precision with fixed FP32 accumulation is a different
numerical question, but does not make the broad two-pass principle new.
Scalar component counts must be translated into actual matrix blocks,
retained-input capacity, conversion and decision costs before comparison.
The absence of a circuit implementation does not remove this prior art.
