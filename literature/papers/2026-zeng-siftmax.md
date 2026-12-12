# SiftMax: Progressive MaxSim Reranking with Quantization Bounds for Multi-vector Retrieval

- Citation key: `zeng2026siftmax`.
- Authors: Ximu Zeng; Yutong Gou; Boyuan Wu; Alexandr Guzhva; Li Liu; Themis Palpanas; Kai Zheng; Cheng Long.
- Version: arXiv2612.00706v1,1December2026; preprint. The manuscript's placeholder journal DOI is not used.
- Source: [primary paper](https://arxiv.org/html/2612.00706v1).
- Reviewed: 2026-12-12; focused Sections2.2–4.4 and setup5.1. Not reproduced.

## Mechanism and comparison boundary

Separately stored one-bit base codes and refinement bits support selective
inner-product evaluation. Bounds compose through token maxima and document
sums; unit-vector geometry propagates bounds to unevaluated queries.

The input RaBitQ bounds are probabilistic. Safe propagation assumes their
simultaneous validity; relaxed propagation can underestimate scores. The
higher-precision stage also uses a heuristic mixed-precision pruning score.
Thus the complete retrieval pipeline is not an unconditional exact-ranking
certificate.

Progressive, decision-guided observation and selective precision access are
already prior art. This retrieval design does not establish a finite-arithmetic
activation controller, nonlinear-network quality or systolic energy savings.
Its split representation is relevant to metadata traffic; original-vector
recovery and free refinement must not be assumed.
