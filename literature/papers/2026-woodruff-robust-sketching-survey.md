# The Adversarial Robustness of Sketching and Streaming Algorithms

- Citation key: `woodruff2026robustsketching`.
- Authors: David P. Woodruff; Samson Zhou.
- Version: arXiv2607.14432v1, 15 July2026; survey/preprint.
- Sources: [record](https://arxiv.org/abs/2607.14432v1), [primary HTML](https://arxiv.org/html/2607.14432v1).
- Reviewed: 2026-12-12; focused Sections3.3–3.4, Theorem3.4.1 and proof; Section3.5 introduction. Other chapters are leads, not reviewed results.

## Mechanism and relevance

The survey distinguishes fresh-instance switching from one-instance reuse
supported by a bounded output-transcript family. Section3.4 reduces the
per-stream failure probability according to that family's size. Section3.5
introduces difference estimators as a stronger route for its streaming setting.

This refresh prevents treating limited-feedback reuse as an unexplored generic
principle. It also provides a current map of alternatives to rebuilding a
prepared observer on every query.

## Limits

Flip-number assumptions for insertion-only statistics do not automatically
hold for changing tensor errors or precision decisions. Reuse needs a proved
execution/transcript restriction and paid native preparation/control work.
Theorem3.4.1's displayed failure-probability numerator appears as `d` in HTML;
the surrounding construction and proof use delta. Consult the original
computation-path lemma rather than interpreting this as another parameter.
No inference controller or hardware-energy result is reproduced here.
