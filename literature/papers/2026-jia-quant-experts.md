# Quant Experts: Token-aware Adaptive Error Reconstruction with Mixture of Experts for Large Vision-Language Models Quantization

- Citation key: `jia2026quantexperts`.
- Authors: Chenwei Jia; Baoting Li; Xuchong Zhang; Mingzhuo Wei; Bochen Lin; Hongbin Sun.
- Version: arXiv2602.24059v1,27February2026.
- Source: [primary text](https://arxiv.org/html/2602.24059v1). The indexed CVPR2026 PDF was inaccessible during this reading.
- Reviewed: 2026-12-12; focused Sections3.1–3.3 and4.4. Not reproduced.

## Mechanism and comparison boundary

Calibration separates shared and token-dependent important channels. Prepared
low-rank shared and routed experts reconstruct different error components.
The runtime router applies prepared absolute residual statistics to current
absolute activations and selects the predicted best expert.

Thus inexpensive input-dependent routing and residual-weighted observations
already have concrete comparators. Selecting a correction expert is distinct
from certifying that no correction is needed. Activation rounding, finite
arithmetic and final-network error need additional contracts.

The hardware comparison uses an analytical FlightLLM-based model for prefill
kernels. It must not be presented as measured silicon energy or as evidence
that every fixed-array implementation is efficient. Router work, stored
experts, source access and underfilled low-rank products belong in a matched
hardware comparison.
