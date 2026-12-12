# Sinking Point: Dynamic Precision Tracking for Floating-Point

- Citation key: `zorn2019sinkingpoint`.
- Authors: Bill Zorn; Dan Grossman; Zach Tatlock.
- Publication: CoNGA 2019, eight pages. DOI `10.1145/3316279.3316283`.
- Source: [author-hosted primary PDF](https://homes.cs.washington.edu/~djg/papers/conga19-zorn-sinking-point.pdf).
- Reviewed: 2026-12-12, focused Sections 1–3.2.1. Prototype not reproduced.

## Mechanism and comparison boundary

Carries precision and exactness metadata with values; operations update that
metadata using operand values and precisions. Generic execution-internal
precision tracking is therefore established prior art.

The authors explicitly describe the analysis as unsound: displayed uncertainty
ranges need not contain the exact result, and gradual roundoff can escape
detection. It cannot be reused as a rigorous acceptance guard. A matrix-level
bound would require separate arithmetic and propagation contracts; neither
metadata bit count nor a software prototype prices a systolic implementation.
