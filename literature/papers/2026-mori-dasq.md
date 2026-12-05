# Rethinking Asymmetric Quantization: Hidden Symmetry in Vision Model Weights

- Citation key: `mori2026dasq`.
- Authors: Masafumi Mori; Shinya Gongyo; Mitsuru Ambai.
- Publication: CVPR 2026, 33609–33620.
- Primary sources: [CVF record/abstract](https://openaccess.thecvf.com/content/CVPR2026/html/Mori_Rethinking_Asymmetric_Quantization_Hidden_Symmetry_in_Vision_Model_Weights_CVPR_2026_paper.html), [paper](https://openaccess.thecvf.com/content/CVPR2026/papers/Mori_Rethinking_Asymmetric_Quantization_Hidden_Symmetry_in_Vision_Model_Weights_CVPR_2026_paper.pdf), [supplement](https://openaccess.thecvf.com/content/CVPR2026/supplemental/Mori_Rethinking_Asymmetric_Quantization_CVPR_2026_supplemental.pdf).
- Reviewed: 2026-12-05. **Primary indexed abstract and supplement excerpts, Appendices A–C**; not a complete PDF reading. Direct PDF access failed during this review.

## Contribution and relevance

Dense and Additive Sparse Quantization (DASQ) separates weight outliers from a
nearly symmetric dense component, enabling zero-point-free computation.
The authors evaluate vision tasks and FPGA hardware. The inspected supplement
describes joint dense/sparse refinement, activation-error folding, integer-only
scaling and hardware consequences of asymmetric offsets. It reinforces that
sparse correction needs an explicit representation and execution path.

## Comparison boundary

Dense-plus-sparse weight decomposition, quantized correction and hardware
implementation already coexist. Those generic ingredients cannot establish
novelty for a Winograd overflow path. Prepared weight optimization differs from
current activation-dependent part presence and routing, but a useful distinction
requires matched quality, matrix/vector work, bank programming and storage.
The inspected material does not establish a calibration-free live policy for
our exact common-scale integer transform contract. That narrower question is
not settled by the title or abstract. No published results were reproduced.
