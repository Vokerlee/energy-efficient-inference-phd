# ComPIM: A Processing-in-Memory Accelerator for Compressed DNNs without Decompression

- Citation key: `lee2026compim`.
- Author: Young Seo Lee.
- Publication: Computers, Materials & Continua90(1),132;2027 volume, online24November2026.
- Source: [primary text](https://www.techscience.com/cmc/v90n1/70070/html).
- Reviewed: 2026-12-04. Status: **full-text focused reading**, partial method coverage.
- Reading focus: §§3.1–3.2; later sections were inaccessible on repeat retrieval.

## Mechanism and relevance

Places digital computation near DRAM arrays. A compressed block represents
small differences from a minimum base; unfavorable blocks retain INT8 values.
The proposed path consumes compressed weights and compresses produced
activations before memory write-back. Base-relative storage and compressed
computation are therefore existing hardware directions.

## Transfer limits

The paper explicitly sends unsupported nonlinear operations through the host
memory interface. This is relevant to checking every consumer of a stored
representation. An INT8-lossless contract does not recover original floating
activations or establish a cheaper normalization buffer. Compressed-domain MAC
algebra, circuit costs and evaluation were not independently reviewed here;
do not transfer the reported gains to a systolic or photonic backend.
