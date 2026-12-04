# GCQ-ViT: Group-Aware Collaborative Post-Training Quantization for Vision Transformers

- Citation key: `peng2025gcqvit`.
- Authors: Pan Peng; Wenbin Guo; Ping Wei; Wei Zhou.
- Publication: ECAI2025 proceedings; publisher online date2026-08-25.
- Source: [primary text](https://journals.sagepub.com/doi/10.3233/FAIA250834).
- Reviewed: 2026-12-04. Status: **full-text focused reading**, §§3.2–3.4,4.1.

## Mechanism and comparison boundary

Combines activation-channel grouping, a shifted logarithmic quantizer and
residual-mean compensation. Grouping uses channel scale/zero-point features;
DDEC adds the mean quantization residual across chosen dimensions. Evaluation
uses calibration samples and PyTorch vision tasks.

Mean-error correction and grouping are therefore existing ideas. The inspected
method does not specify a causal packed source format, live correction-state
lifetime or finite-port implementation of that mean correction. Its calibration
setting does not alone prove when every compensation statistic is acquired;
do not call all its mechanisms offline without checking deployment code.
Compare the actual residual source, decision timing and correction cost.
A smaller source norm or a software accuracy result is not target-array energy.
