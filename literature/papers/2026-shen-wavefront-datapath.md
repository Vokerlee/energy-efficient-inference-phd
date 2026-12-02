# Data-path co-optimization for wavefront-fed systolic-array FPGA-CNN accelerators

- Citation key: `shen2026wavefront`.
- Authors: Jiajie Shen; Jing Chen; Ruiyong Zhao; Yibo Hu.
- Publication: IEICE Electronics Express, advance online 2026-11-21; article 23.20260460.
- Primary text: [publisher/source](https://www.jstage.jst.go.jp/article/elex/advpub/0/advpub_23.20260460/_article).
- Reviewed: 2026-12-02. Full-text focused reading: §§3.1–3.5 and §4 evaluation setup; publisher metadata checked separately; no implementation reproduction.

## Mechanism and comparison boundary

The design combines skew-aware bank/byte addressing, validity-based omission of padding-only positions and overlap-column copy markers. A local frontend reconstructs reused columns before their MACs: stream compression does not remove those multiplications.

Evaluation uses INT8/INT32 arithmetic with multiplier/shift requantization, cycle-accurate RTL and post-route FPGA timing. Backbone replay omits external-memory latency. This is a strong dataflow baseline, not target-chip energy evidence.

For dynamic quantization, a reused physical value can require a different code under a new consumer scale. The inspected reuse path does not by itself establish that numerical contract. Comparing extensions requires charging local reconstruction, scale metadata, re-encoding and real memory interfaces; generic overlap reuse is established.
