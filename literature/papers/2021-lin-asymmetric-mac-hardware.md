# Asymmetric quantization of multiple-and-accumulate operations in deep learning processing

- Citation key: `lin2021asymmetricmac`.
- Inventors: Chien-Hung Lin; Pei-Kuei Tsung; Chi-Ming Chen; Meng-Hsuan Cheng; ShengJe Hung. Assignee: MediaTek.
- Publication: US10977001B2, 2021-04-13; priority 2018-02-05; earlier publication US20190243610A1.
- Source: [published disclosure](https://patents.google.com/patent/US10977001B2/en).
- Reviewed: 2026-12-05, focused full-text reading of circuits300/400/500, Winograd equations4–6 and claims11/19; not a legal opinion or reproduced implementation.

## Existing mechanism and comparison boundary

The disclosure combines asymmetric operand MACs with an activation-sum accumulator,
prepared weight-dependent terms and scalar multiply/add corrections. Activation
sums may be reused across output filters. It explicitly applies the construction
to Winograd-transformed inputs and weights, followed by the inverse transform.

Consequently, neither compensation for offsets on both Winograd operands nor
an accompanying hardware accumulator is a new research contribution by itself.
This focused reading does not establish a current-row midpoint/headroom selector,
a particular K256/N128 packing policy, or its measured energy on modern decoders.
Those require separate algorithm, arithmetic-width, memory and evaluation evidence.
The disclosure is prior-art evidence, not proof of deployed silicon or performance.
