# TAO: Tolerance-Aware Optimistic Verification for Floating-Point Neural Networks

- Citation key: `yao2026tao`.
- Authors: Jianzhu Yao; Hongxu Su; Taobo Liao; Zerui Cheng; Huan Zhang; Xuechao Wang; Pramod Viswanath.
- Version: arXiv:2510.16028v4, 6 June 2026; EuroSys 2026, DOI 10.1145/3767295.3803612. Earlier v1 uses the name NAO.
- Sources: [current record](https://arxiv.org/abs/2510.16028); [reviewed primary version](https://arxiv.org/html/2510.16028v4); [publisher](https://doi.org/10.1145/3767295.3803612).
- Reviewed: 2026-12-09; focused primary v4 Sections 3.1, 5.3–5.4 and 7. Protocol not reproduced.

## Mechanism and assumptions

Accepts floating-point discrepancies through operator-local theoretical bounds
and cross-hardware calibrated percentile profiles. A graph dispute narrows to
one operator; adjudication uses a canonical-reference bound check or committee
re-execution and threshold voting.

Section 3.1 separates intra-operator propagation from fresh rounding, excludes
network-wide propagation and explicitly ignores numerical error in computing
the bounds themselves. Its first-order templates and empirical thresholds must
not be silently promoted to unconditional, outward-rounded certificates.

## Relevance and comparison scope

Optimistic neural-computation verification with tolerances is established prior
art. Its acceptance relation differs from agreement with one prescribed custom
arithmetic and complete quantization-controller state. Such agreement requires
an explicitly different observation contract, not simply tighter thresholds.
Reported costs and attack results remain author measurements.
