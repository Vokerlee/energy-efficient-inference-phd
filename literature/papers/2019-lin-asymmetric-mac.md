# Asymmetric quantization of multiple-and-accumulate operations in deep learning processing

- Citation key: `lin2019asymmetricmac`.
- Authors: Chien-Hung Lin; Pei-Kuei Tsung; Chi-Ming Chen; Meng-Hsuan Cheng; ShengJe Hung.
- Source: [primary technical disclosure](https://patents.google.com/patent/US20190243610A1/en).
- Publication: US20190243610A1, published2019-08-08, original assignee MediaTek Inc.
- Reviewed:2026-12-01. Focused technical reading of the Fig.3–5 accumulator/MAD circuits and the Winograd application in equations4–6; technical comparison only.

## Mechanism and comparison boundary

Discloses parallel input sums, prepared weight sums, offset products and
post-MAC correction, explicitly including Winograd-transformed operands.
Equations4–6 restore centered products from asymmetrically encoded values.
The correction-unit count varies with required throughput; the vector
correction is therefore an explicit resource rather than a free epilogue.

This is close technical prior art for shifting transformed integer vectors
into a narrow physical multiplier and recovering their product through
scalar/vector corrections. That identity and its hardware implementation
cannot be claimed as new. A current-tile legality/cost policy, scale
alignment and complete-network behavior remain separate questions. The
disclosure does not measure our K256/N128 pipeline or prove a useful net
energy result. No implementation was reproduced or legal assessment made.
