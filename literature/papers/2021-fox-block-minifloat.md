# A Block Minifloat Representation for Training Deep Neural Networks

- Citation key: `fox2021blockminifloat`.
- Authors: Sean Fox; Sevedramim Rasoulinezhad; Julian Faraone; David Boland; Philip Leong.
- Version: ICLR2021.
- Source: [primary text](https://openreview.net/pdf?id=6zaTwpNSsQ2).
- Reviewed:2026-12-04. Focused primary full text: Sections2–3 and5.

## Mechanism and comparison boundary

Blocks share an exponent bias while individual values retain narrow floating-point fields. The work co-designs arithmetic and training, including exact accumulation and synthesized units. Shared-bias exponent compression is therefore established. GPU arithmetic emulation and unit synthesis do not establish another implementation’s complete-system cost or preservation of a later integer quantizer.
