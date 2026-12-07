# Quantization Error Is Spectrally Flat: A Single Random Probe Is a Calibrated, Data-Free Sensitivity Estimator, with Application to Budget-Targeted Mixed-Precision Quantization at 400B Scale

- Citation key: `kennedy2026ram`.
- Authors: I. Kennedy; T. Kennedy.
- Version: arXiv2609.33923v2,29September2026; author preprint.
- Source: [primary text](https://arxiv.org/html/2609.33923v2).
- Reading: focused Sections3.1–3.5,4.3–4.5 and limitations,2026-12-08; unreproduced.

## Mechanism and comparison boundary

RAM profiles candidate weight precisions using synthetic propagated inputs,
then performs budget-constrained allocation with divergence guardrails.
An isolated Gaussian probe estimates weight-error Frobenius energy; the
propagated allocation signal additionally reflects the model's input geometry.

The paper separates isolated estimator concentration, propagated variability,
ranking agreement and actual allocation quality. Improved prediction of a
local objective need not improve the final allocation.

This is a data-free offline weight-allocation comparator, not a current-input
activation controller. Its measured isolated RTN spectra do not establish
concentration for activation residuals multiplied by fixed weights, or for
errors selected using feedback from the same probes. Random norm estimation
itself is established; online hardware service remains a separate question.
