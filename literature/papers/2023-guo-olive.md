# OliVe: Accelerating Large Language Models via Hardware-friendly Outlier-Victim Pair Quantization

- Citation key: `guo2023olive`.
- Authors: Guo, Cong; Tang, Jiaming; Hu, Weiming; Leng, Jingwen; Zhang, Chen; Yang, Fan; Liu, Yunxin; Guo, Minyi; Zhu, Yuhao.
- Publication: ISCA, 2023.
- Source: [paper](https://arxiv.org/abs/2304.07493v1); [full text reviewed](https://arxiv.org/pdf/2304.07493v1).
- Reviewed: 2026-11-08. Status: **full-text focused reading**.
- Reading focus: Outlier-victim encoding, pruning, and hardware alignment.
- Evidence: Algorithm/architecture evaluation.

## What it establishes

Sacrifices nearby ordinary values to encode outliers in a memory-aligned representation for weights and activations.

## Relevance to our goals

Shows why local pairing and encoding can matter more than raw outlier count.

## Limits and transfer conditions

Victim removal is an additional approximation. Locality assumptions and quality loss must be checked; activation-only gains cannot be inferred from combined weight/activation changes.

## Encoding and execution refresh — 2026-12-07

Rechecked [primary Sections3.1/3.3/3.4](https://horizon-lab.org/pubs/isca23-olive.pdf),
Algorithms1–2 and the threshold-selection discussion. The local encoder reads
two values, distinguishes their pair type and prunes a victim; when both are
outliers, it retains the larger and prunes the other. The reserved identifier
occupies a normal-value code. Abfloat decoding adds an exponent bias and
uses integer shifts; there is no requirement to preserve a separate FP16
outlier multiplier.

Section3.4 chooses the outlier threshold through an MSE-based quantization
framework. Do not equate that parameter selection with a newly budgeted live
block decision, or dismiss local input-dependent pair encoding as offline.
For a proposed sparse-HIGH packet, compare aligned pair storage/decoding and
the different error introduced by victim pruning. Preserving every fine
quantized value avoids that pruning approximation, but sparse indices,
buffering, weight-row gathers and simultaneous correction still need pricing.
No results or implementation are reproduced in this refresh.
