# Integer-Exact Microscaling: Accurate 4-Bit Weight Formats for INT8 Matrix Units

- Citation key: `kang2026integerexact`.
- Authors: Shinyoung Kang; Junhyung Ahn; Yujun Kim; Jungho Park; Andrew Jamieson.
- Version: arXiv2611.00486v2, 1 December2026; preprint.
- Source: [primary text](https://arxiv.org/html/2611.00486v2).
- Reviewed: 2026-12-06. Status: **focused primary-text reading**, Sections3,5,9 and AppendixJ activation bypass. Version1 has a different title and author list.

## Mechanism and boundary

Prepared low-bit weights combine a row scale, integer block multiplier and
integer code, bounded to fit INT8. Standard MXFP4 permits exact scale folding
when block exponents span at most three. Implemented integer kernels provide
a strong portability comparator; scale absorption itself is established.

Activations use per-token INT8. An optional largest-input float bypass is
simulated, with its correction kernel explicitly unimplemented. This does not
establish our cheap live-activation controller, but is relevant prior art for
outlier correction. Compare preparation, source grouping, arithmetic and
physical service; their timings are not our array's energy. Their weight-row
statistics do not predict runtime activation eligibility.
