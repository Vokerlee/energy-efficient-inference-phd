# On a combinatory detection problem I

- Citation key: `lindstrom1964detection`.
- Bernt Lindström. A Magyar Tudományos Akadémia Matematikai Kutató
  Intézetének Közleményei 9(1–2), 195–207, 1964.
- [Primary repository and metadata](https://real.mtak.hu/189070/),
  [primary text](https://real.mtak.hu/189070/1/cut_MATKUTINT_1964_1_-_2_pp195_-_207.pdf).
- Focused reading, 15 December 2026: Introduction and Section 2,
  printed pages 195–196, including the detecting-matrix definition and
  bounded-difference kernel criterion. Later constructions/proofs unaudited.

## Existing apparatus and transfer boundary

Detecting matrices distinguish finite source vectors through fewer linear
measurements. The inspected definition expresses injectivity on binary
vectors as absence of a nonzero bounded difference in the matrix kernel.
This already separates finite-alphabet distinguishability from real rank.

A quantized-response storage argument therefore needs more than asserting
that a rank-deficient matrix can retain all finite source information.
Its actual source domain, coefficient alphabet, output precision and decoding
cost must be stated. Exact real measurements in a detection model do not
establish native FP32 accumulation, a legal low-precision matrix input,
inexpensive decoding or neural prevalence. No original construction or
experiment was reproduced or transferred to accelerator energy.
