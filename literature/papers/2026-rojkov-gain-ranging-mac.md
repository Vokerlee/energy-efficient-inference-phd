# Investigating Energy Bounds of Analog Compute-in-Memory with Local Normalization

- Citation key: `rojkov2026gainranging`.
- Authors: Brian Rojkov; Shubham Ranjan; Derek Wright; Manoj Sachdev.
- Publication: arXiv2602.08081v2,8 June2026.
- Source: [primary text](https://arxiv.org/html/2602.08081v2).
- Reviewed: 2026-12-06. Focused reading: SectionsIII-B–E,IV and ADC/logic energy model.

## Mechanism and comparison limits

Gain-ranging normalizes inputs, weights and MAC outputs using exponent-controlled capacitive weighting and digital bookkeeping. Normalization granularity trades analog signal swing against exponent-processing logic. The analysis separates dynamic range from precision and studies signal shrinkage and ADC energy.

This is actual data-dependent arithmetic architecture, not merely a prepared neural layer map. Generic live normalization or reduced conversion resolution is therefore insufficient novelty. Circuit evidence includes post-layout simulation; system claims use energy models and statistical conditions, not reproduced full-network inference. Per-unit exponent logic, noise/ADC assumptions and granularity costs must accompany transfer to an integer systolic or photonic backend.
