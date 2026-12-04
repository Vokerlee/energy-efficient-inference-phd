# WACT: Lossless Compression of INT8 Weights and Activations to Reduce Data Traffic in Edge NPU Memory Hierarchies

- Citation key: `lee2026wact`.
- Authors: Minseo Lee; Munhyeon Kim.
- Publication: Electronics15(17),3811,2026.
- Source: [primary text](https://www.mdpi.com/2079-9292/15/17/3811).
- Reviewed: 2026-12-04. Status: **full-text focused reading**.
- Reading focus: §§3.1–3.3,4.1.3,4.4.4–4.5.

## Mechanism and relevance

Combines multiple lossless INT8 codecs with calibrated, frozen per-identity
policies. A runtime guard chooses RAW when the complete compressed packet,
including metadata and16-byte alignment, would not be smaller. Packet
serialization, full-model reinjection and bounded access projections are
established comparison requirements, not a new contribution by themselves.

## Decision timing and limits

Activation scales and codec choices use32 calibration images. The live guard
compares packet sizes; it does not select lossy precision from a current error
budget. The implemented single-tile encoder replays source values in two phases;
multitile software policies exceed its hardware scope. Its codec-inclusive
energy sensitivity can exceed RAW despite fewer downstream bytes. Preserve
these boundaries when considering a memory-side baseline.
