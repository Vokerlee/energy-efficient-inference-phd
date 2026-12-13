# SnipSnap: A Joint Compression Format and Dataflow Co-Optimization Framework for Efficient Sparse LLM Accelerator Design

- Citation key: `wu2026snipsnap`.
- Authors: Junyi Wu; Chao Fang; Zhongfeng Wang.
- Version/publication: ASP-DAC2026 per primary metadata; DOI10.1109/ASP-DAC66049.2026.11420607; arXiv2509.17072v2,27September2025.
- Source: [primary record](https://arxiv.org/abs/2509.17072v2).
- Reviewed:13December2026. **Primary abstract and metadata only.** Full text, formal details, implementation and experiments not audited or reproduced.

## Existing direction

The abstract describes hierarchical compression-format encoding, an adaptive compression engine and a progressive search over formats and dataflows. Joint representation/dataflow exploration is therefore an existing comparator, even though its evaluated application is LLM inference.

## Research boundary

An LLM workload does not make the underlying design abstraction irrelevant to compute-bound systems. Conversely, an adaptive engine named in the abstract does not establish its exact decision timing, calibration needs, source-availability assumptions or native arithmetic. Those require full-text inspection. Reported framework speed and memory-energy savings are not transferred to another architecture or treated as a comparative-fidelity certificate. No model, search or accelerator was reproduced.
