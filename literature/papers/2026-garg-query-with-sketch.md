# Systematic Data Structure Lower Bounds via the Query-With-Sketch Model

- Citation key: `garg2026querysketch`.
- Authors: Sumegha Garg; Songhua He; Yuanzhi Li; Periklis A. Papakonstantinou; Xin Yang.
- Publication: CCC 2026, LIPIcs 383, 41:1–41:44; DOI 10.4230/LIPIcs.CCC.2026.41.
- Source: [primary text](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CCC.2026.41).
- Reviewed: 2026-12-12. Focused Introduction, Section 2.1 definitions and Lemma 8 statement; application proofs and implementation not audited; no reproduction.

## Established apparatus and comparison boundary

Separates preprocessing information from later accesses to stored input.
The systematic model permits updates to its auxiliary state; the query-with-sketch
model specifies adaptive probe transcripts for a fixed function. Conditional
uncertainty of answers supplies a lower-bound method without requiring full
input reconstruction.

Thus retained information plus later consumer queries is already a general
scientific object. Neither a tensor vocabulary nor an elementary transcript
count establishes new theory. Input accessibility, request timing and the
distinction between one requested output and a joint answer remain essential.

For streamed AI systems, a worthwhile specialization must contribute a useful
bound, construction or reduction under explicitly justified dependencies and
service constraints. Probes here are information accesses; their counts alone
do not measure accelerator latency or energy. The inspected claims do not
establish a complete model for finite numerical arithmetic, producer
recomputation or bank contention. This scope difference is not a novelty proof.
