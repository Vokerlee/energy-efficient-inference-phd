# M2XFP: A Metadata-Augmented Microscaling Data Format for Efficient Low-bit Quantization

- Citation key: `hu2026m2xfp`.
- Authors: Weiming Hu; Zihan Zhang; Haoyan Zhang; Chen Zhang; Cong Guo; Yu Feng; Tianchi Hu; Guanglin Li; Guipeng Hu; Junsong Wang; Jingwen Leng.
- Version/publication: ASPLOS 2026; DOI10.1145/3779212.3790185; author-hosted17-page paper.
- Source: [primary full text](https://chenzhangsjtu.github.io/files/2026-ASPLOS-M2XFP.pdf).
- Reviewed: 2026-12-05. Status: **full-text focused reading**.
- Reading focus: Sections4.4 and5.1–5.5, Algorithm1, Figures9–12 and Table5.

## Mechanism and comparison boundary

Activations use online group scaling and element-level mantissa refinement;
weights use prepared subgroup-scale search. The activation encoder selects a
subgroup maximum, refines its representation and packs metadata deterministically.
Hardware includes separate scale/metadata streams, a two-stage encoder, top-1
decoding and augmented systolic PEs with correction arithmetic.

This is direct prior art for inexpensive online outlier metadata and joint
format/hardware design. Its extra bits improve low-bit representation; they are
not a guarantee of exact future coarser-grid queries. Compare actual encoding,
PE changes, correction work and access layout. LLM evaluation and synthesized
component estimates do not establish a different workload's measured energy.

## Correction placement reread — 2026-12-06

Section5.4/Figure11 already combines an eight-element baseline FP4 datapath
with an auxiliary correction MAC and fixed-point partials before FP32
retirement. Section5.3 resolves subgroup top-1 ties deterministically; Section5.5
generates candidates and packs refinement in two encoding stages. Moving a
correction before FP32 conversion is therefore not a new principle. A separate
bounded signed-integer correction path still needs its own resource comparison.
