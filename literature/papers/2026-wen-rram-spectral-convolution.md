# RRAM-Based Spectral-Domain Convolution Accelerator for Reliable and Energy-Efficient CNN Inference

- Citation key: `wen2026spectralrram`.
- Authors: Jianan Wen; Andrea Baroni; Christian Wenger; Milos Krstic; Leticia Maria Bolzani Pöhls.
- Publication: IEEE TVLSI 34(3), March 2026; DOI 10.1109/TVLSI.2025.3644141. First online publication: 23 December 2025.
- Source: [institution-hosted published paper](https://www.ihp-microelectronics.com/php_scripts/publications/full_text_final_files/wen-rram-based_spectral-domain_convolution_accelerator_for_reliable_and_energy-efficient_cnn_inference-2026.pdf).
- Reviewed: 2026-12-10. **Focused primary reading**: Sections III-D, IV-E and V; evaluation setup inspected. No reproduction.

## Mechanism and comparison boundary

RRAM crossbars implement Fourier transforms and spectral channel contractions.
Hermitian redundancy permits an address-based halt in the second transform
axis. This early termination removes redundant conjugates; it is not an
input-dependent approximate-quality stopping rule.

Layer mapping first compares modeled energy and then tests dataset accuracy
under measured device variability. The selected spatial/spectral assignment
is prepared through that process, rather than autonomously recomputed for each
activation block. Cropping after the inverse transform is explicit.

This is a close analog-hardware domain-selection control. Its simulation and
converter assumptions do not characterize our systolic or optional photonic
backend. An online bounded-error policy remains a distinct question; neither
that distinction nor a keyword match establishes novelty or practical payoff.
