# End-to-End Inference Optimization for Deep Learning-based Image Upsampling Networks

- Citation key: `colbert2023upsamplingthesis`.
- Author: Ian Colbert; UC San Diego PhD dissertation,2023.
- Sources: [institutional record](https://escholarship.org/uc/item/21q014c9),
  [full PDF](https://escholarship.org/content/qt21q014c9/qt21q014c9.pdf).
- Reviewed:2026-12-06. Status: **full-text focused reading**.
- Focus: Sections6.4.2 and6.5.1, Algorithm12, Equations6.24–6.28,
  printed pp.107–112 (PDF pp.126–131).

## Findings and relevance

Prepared kernel aggregation converts nearest-neighbor resize convolution into
an equivalent transposed convolution, avoiding replicated activation storage.
For scale2/kernel3, the ideal dense MAC ratio is4/9. This extends the existing
[2021 comparator](2021-colbert-upsampling.md); generic replication elimination
or prepared coefficient folding is already established.

The cost model assumes perfect compute/communication overlap for latency.
Energy adds compute, memory and constant-power duration terms; Table6.1 assumes
a GPU and FP32. These are optimistic analytical assumptions, not measured
energy or target-array prices. Zero-skipping overhead is explicitly excluded.

A strong comparison must therefore include unexpanded-source/fused-resize
controls before attributing capacity gains to quantization. Prepared weight
aggregation differs from reusing unchanged weights with virtual source reads;
rounding, boundaries, ports and output phases still require validation. These
sections do not validate our live producer quantizer or finite-ARG schedules.
No result is reproduced by this reading; it establishes no new algorithm priority.
