# torch.fx: Practical Program Capture and Transformation for Deep Learning in Python

- Citation key: `reed2022torchfx`.
- Authors: James K. Reed; Zachary DeVito; Horace He; Ansley Ussery; Jason Ansel.
- Publication: MLSys2022; preprint `2112.08429v1`, 2021-12-15.
- Sources: [conference PDF](https://proceedings.mlsys.org/paper_files/paper/2022/file/7c98f9c7ab2df90911da23f9ce72ed6e-Paper.pdf), [preprint HTML](https://arxiv.org/html/2112.08429v1).
- Reviewed2026-12-06: focused preprint full-text reading, Sections4.1–4.2,5.6,6.2–6.4;
  conference front matter checked. Performance not reproduced.

## Relevance and limits

Configurable symbolic capture exposes a compact DAG for quantization, fusion,
scheduling, analysis and hardware lowering. Graph-based numeric rewriting is
therefore established infrastructure. The quantization case study includes
observer preparation, calibration and conversion; graph access alone is not a
calibration-free runtime precision algorithm.

Section5.6 deliberately omits general alias/mutation analysis. Visible users
therefore support a restricted producer/consumer experiment, not a proof for
arbitrary Python side effects or in-place behavior. Typed source storage still
needs explicit consumer contracts, memory lifetime and physical-cost validation.
