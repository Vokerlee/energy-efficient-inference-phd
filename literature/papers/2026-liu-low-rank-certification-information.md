# Information Limits of Low-Rank Approximation Certification

- Citation key: `liu2026lowrankcertification`.
- Authors: Kang Liu; Bohao Qu.
- Version: arXiv:2610.03321v1, 2 October 2026; preprint.
- Source: [primary text](https://arxiv.org/html/2610.03321v1).
- Reviewed: 2026-12-11. **Focused primary reading**: introduction, Section 3.1 and Corollary 3.2, Section 4's family assumptions, Section 5's stopping-cost definition. Full proofs, constants and experiments not independently reproduced.

## Mechanism and comparison boundary

Studies certification through paid forward operator queries. Cached validation
responses support nested approximation paths whose complete candidate family
is independent of validation; traversal and final selection may be adaptive.
Mean-square output certification uses a known input second moment. Validation
work and excess construction before acceptance are explicitly balanced.

Information and stopping costs of certificates are direct prior. Its mean-square
ratio is not a guarantee for each current activation or its conditional
quantization error. The lower-bound oracle charges all available operator
observations; it cannot be transferred blindly to explicit fixed weights with
prepared offline metadata. Reusing checks across candidates also needs the
stated family independence. A tensor controller still requires paid current-data
observation, finite arithmetic and actual dataflow/quality evidence; a different
application alone establishes no novelty.
