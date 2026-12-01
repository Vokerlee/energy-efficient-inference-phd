# Expanding the Edge: Enabling Efficient Winograd CNN Inference With Deep Reuse on Edge Device

- Citation key: `zhang2023drew`.
- Authors: Feng Zhang; Ruofan Wu; Jiawei Guan; Zhen Zheng; Xiaoguang Guo; Xiao Zhang; Xiaoyong Du; Xipeng Shen.
- Publication: IEEE TKDE35(10):10181–10196,2023; DOI10.1109/TKDE.2023.3269017.
- Primary source: [paper](https://jamesthez.github.io/files/zhang-tkde23.pdf).
- Reviewed: 2026-12-01. Reading status: **Focused author-hosted full text: SectionsII-C–V and evaluation setupVII-A**.

## Contribution and comparison boundary

DREW clusters current input tiles, computes centroid filtering results and
reuses them for cluster members. It explicitly treats reuse as lossy,
exposes clustering granularity/hash count and includes online clustering
cost. SectionV-B batches random-projection LSH as an additional GEMM;
bucket mapping and centroid construction are further work.

Runtime similarity reuse with Winograd is therefore already studied, not
an unexplored topic. Exact equal-code reuse and guarded algebraic
substitution have different numerical contracts, but still need this
stronger reuse comparator. An arbitrary approximate centroid policy does
not inherit an exact-output guarantee.

Benchmarks use classical CNNs and CPU/edge platforms; parameters are
explored for accuracy/performance and the paper discusses fine-tuning.
Published gains do not establish benefit on modern generative decoders or
another array. Pricing projections, buckets, centroids, temporary storage
and result fan-out is essential. Results were not reproduced here.
