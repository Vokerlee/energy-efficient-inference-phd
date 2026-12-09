# Information Limits and Output Geometry for Quantized Attention

- Citation key: `anonymous2026attentiongeometry`.
- Authors: anonymous submission; identity not inferred.
- Version: ICLR2027 submission43402, forum `vy1szamWxJ`; under review, not an accepted conference paper.
- Sources: [primary forum](https://openreview.net/forum?id=vy1szamWxJ); [primary PDF](https://openreview.net/pdf?id=vy1szamWxJ); [secondary discussion mirror](https://acceptodds.com/papers/iclr2027-43402).
- Reviewed: 2026-12-09. **Secondary-only reading** of mirrored abstract, review summaries and author replies. Primary forum/PDF returned a browser-verification challenge. Full theorem statements, proofs and artifacts remain unverified.

## Reported mechanism and comparison boundary

The mirrored material describes scalar output-error envelopes combining value
range, mean and variance with probability likelihood-ratio information. It
claims attainable bounds and distinguishes direct output geometry from total
variation converted through a value-range bound. Author replies discuss
additional KV-group decisions, model-quality evaluation and calibrated local
tolerances beyond the original GPT-2 replay.

These are source-reported claims, not independently verified results. The
material identifies a close comparator for tighter receiver-aware certificates:
centering, probability-ratio bounds and joint moment constraints cannot be
presented as unexplored principles. Exact scope and optimality require the
primary theorem assumptions. Reviews or ratings do not prove correctness.

Original-KV retention, outward moment construction, fallback and serving costs
remain relevant to the stated deployment. The mirrored replies distinguish
quality/gate evidence from physical transfer and latency measurements. They do
not establish a cheap live probability-code generator or a monitor for our
fixed-array datapath. Missing hardware evaluation alone is not novelty; a
specific algorithm must add a useful mechanism and price its observations.
