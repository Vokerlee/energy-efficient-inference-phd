# Design and FPGA implementation of fast convolution algorithm based on 3D-Winograd

- Citation key: `lin2021winograd3d`.
- Authors: Keyu Lin; Hongxu Jiang; Yonghua Zhang; Rongzi Cong.
- Publication: Journal of Beijing University of Aeronautics and Astronautics,47(9),1900–1907,2021; DOI10.13700/j.bh.1001-5965.2020.0310.
- Source: [publisher](https://bhxb.buaa.edu.cn/bhzk/cn/article/doi/10.13700/j.bh.1001-5965.2020.0310).
- Reviewed: 2026-11-30. Status: **publisher abstract, figure captions and tables only**; full derivation not reviewed.

## Findings and relevance

Combines a multidimensional Winograd extension, tiling, low-bit input/weight
quantization and shift-based arithmetic in an FPGA design. Extending Winograd
to3D and quantizing that implementation are existing hardware directions.

## Limits

The abstract's roughly sevenfold wording and Table1's7% latency comparison
are not interchangeable; no performance ratio is adopted here. The accessible
material does not establish a live range/outlier controller, video-generation
fidelity or mapping to a fixed-K/N array. Causal chunk boundaries, buffering
and output precision require independent comparison.
