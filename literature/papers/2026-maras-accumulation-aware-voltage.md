# Adapting DNNs to Embrace Voltage Scaling Induced Errors via Accumulation-Aware Quantization

- Citation key: `maras2026accumulationvoltage`.
- Authors: Alexis Maras; Panagiotis Chaidos; Georgios Alexandris; Dimitrios Soudris; Sotirios Xydis.
- Version reviewed: arXiv:2610.33824v1, 24 October 2026; manuscript lists ICCAD 2026 and DOI `10.1145/3831252.3834137`.
- Source: [primary text](https://arxiv.org/html/2610.33824v1).
- Reviewed: 2026-12-12, focused Sections 3–5.2.3. Hardware and model results not reproduced.

## Mechanism and comparison boundary

Characterizes voltage-dependent accumulator timing, masks unreliable high
bits and gates corresponding logic. Quantization, pruning and accumulator-aware
fine-tuning constrain numerical range. Layer frequency settings are gathered
offline during fine-tuning; runtime transitions use those prepared settings.

This couples arithmetic, model quality and energy beyond operand bit widths.
It is a relevant systolic-hardware comparator, not evidence that a live
roundoff-budget controller is already implemented. Its post-layout results
cannot price our datapath. The stated weight-norm range condition also assumes
zero-sum weights; transfer requires checking that assumption and prefix safety.
