# High Performance Implementation of 3D Convolutional Neural Networks on a GPU

- Citation key: `lan2017winograd3dgpu`.
- Authors: Qiang Lan; Zelong Wang; Mei Wen; Chunyuan Zhang; Yijie Wang.
- Publication: Computational Intelligence and Neuroscience, 2017, article8348671,8pages; DOI10.1155/2017/8348671.
- Source: [primary full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC5698830/).
- Reviewed:2026-12-04. Status: **full-text focused reading**, §§3.2–3.3 and implementation discussion; a later page retrieval encountered a captcha.

## Mechanism and comparison boundary

Derives tensor-product3D Winograd and maps transformed coordinates to separate
matrix multiplications. Channel reduction precedes the inverse transform.
For F(2,3), the stated inverse counts are four additions in1D and24in2D;
these operations remain outside the reduced product count. GPU layout
reorganization and transform kernels contribute additional work.

Use as an established algebra and implementation baseline for video
convolutions. A three-dimensional transform, separate-coordinate GEMMs or
inverse-after-channel-reduction is not a new contribution. Its GPU comparison
does not determine fixed-width array clocks, bank traffic, runtime activation
precision or generative-model quality. Full/tail causal chunks and external
K-partial emission require explicit accounting for another architecture.
