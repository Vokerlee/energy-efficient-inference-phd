# Multi-Objective Weighted Sampling

- Citation key: `cohen2015multiobjective`.
- Authors: Edith Cohen.
- Publication/version: HotWeb2015; extended arXiv1509.07445v6,13June2017 reviewed.
- Source: [primary text](https://arxiv.org/html/1509.07445v6).
- Reviewed: 2026-12-09. Focused primary reading: SectionsII–III, LemmaIII.1, TheoremIII.1 and ForEach/ForAll distinction inIX; no reproduction.

## Mechanism and comparison boundary

Coordinated samples use the same per-key randomness across objectives.
Their union includes each key with the maximum dedicated inclusion probability.
The normalized maximum-weight envelope controls sample-size overhead, ranging
from one for identical objectives to their count for disjoint supports. Upper
bounds on inclusion probabilities may replace exact probabilities when estimators
use the actual chosen inclusion probabilities.

Thus max-envelope sharing, inverse-probability estimates and simultaneous-objective
sampling are established foundations. ForEach quality is weaker than a uniform
ForAll statement; adaptive selection requires the correct guarantee.

A key-level sample-size theorem does not determine matrix tile count, gathering
cost, grouped quantization, finite arithmetic or accelerator energy. Applying the
framework to attention still needs causal probability bounds and a realizable
packing/execution mechanism; changing the application alone is not novelty.
