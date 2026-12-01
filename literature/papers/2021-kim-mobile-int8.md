# Performance Evaluation of INT8 Quantized Inference on Mobile GPUs

- Citation key: `kim2021mobileint8`.
- Authors: Sumin Kim; Gunju Park; Youngmin Yi.
- Publication: IEEE Access 9, 164245–164255, 2021.
- DOI: 10.1109/ACCESS.2021.3133100.
- Primary source: [author-university publication record](https://pure.uos.ac.kr/en/publications/performance-evaluation-of-int8-quantized-inference-on-mobile-gpus/).
- Reviewed: 2026-12-01. Status: **abstract/metadata screening only**.
- Full-text publisher access was not obtained; mirror search excerpts are not treated as a verified reading.

## Established overlap

The institutional abstract describes symmetric/asymmetric and per-layer/channel
INT8 methods, including F(2x2,3x3) Winograd with INT4 weights and INT6 inputs.
Reduced pre-transform code range to support INT8 Winograd is therefore already
published. Evaluates classification quality and mobile GPU performance.

## Outstanding reading

The abstract does not resolve current activation range selection, observation
cost, exact transform representability, correction handling or causal chunks.
Do not infer that its runtime quantization is autonomous or entirely offline.
It is a required narrow-code baseline before claiming a new INT6/7-plus-Winograd
algorithm. Its mobile GPU measurements do not establish energy on another
matrix engine. Full text and precise numerical contracts remain to be checked.
