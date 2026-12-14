# A Metric Driven Approach to Mixed Precision Training

- Citation key: `rasquinha2024metric`.
- Mitchelle Rasquinha; Gil Tabak, as ordered in the arXiv record.
- [arXiv2408.02897v1](https://arxiv.org/abs/2408.02897v1), submitted6August2024;
  [primary PDF](https://arxiv.org/pdf/2408.02897v1).
  The PDF orders Tabak first and carries an ASSYST/ISCA2023 header.
- Reviewed14December2026: SectionsIII–IV through the conclusion in the
  [OpenReview reference copy](https://openreview.net/references/pdf?id=8pWzdoZYN4);
  arXiv metadata/PDF opening checked separately. Numerical plots/tables,
  implementations and experiments were not independently reproduced.

## Mechanism and comparison boundary

The study compares INT8/E4M3/E5M2, dynamic operand scaling, granularity and
rounding. Baseline BERT tensor statistics guide interpretation of format
behavior. Its product-error metric uses `|L||R|` as denominator, which can
greatly exceed a cancelled product `|LR|`. It is not relative accuracy against
each output value.

Their max-aligned scaling is not restricted to powers of two. The documented
saturation and below-minimum-subnormal-to-zero conventions also differ from
nearest gradual-subnormal reconstruction. Exact observer thresholds under
another codebook contract cannot be transferred directly.

Statistical guidance of format choice is established prior. The inspected
work does not supply the particular source-normalized append/merge observer
or hardware acquisition rule considered here; that boundary alone establishes
neither novelty nor practical benefit. BERT training evidence is not an
autonomous inference-error certificate or target-device energy measurement.
