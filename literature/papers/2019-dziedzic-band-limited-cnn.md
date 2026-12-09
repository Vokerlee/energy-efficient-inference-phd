# Band-limited Training and Inference for Convolutional Neural Networks

- Citation key: `dziedzic2019bandlimited`.
- Authors: Dziedzic, Adam; Paparrizos, John; Krishnan, Sanjay; Elmore, Aaron; Franklin, Michael.
- Source: [primary text](https://proceedings.mlr.press/v97/dziedzic19a.html).
- Reviewed: 2026-12-10. **Focused primary reading**: Primary paper Sections 3–4.2, especially Figures 3–4; author-hosted PDF inspected. No reproduction.

## Mechanism and research boundary

FFT-domain band limiting reduces spectral products and intermediate storage.
Besides fixed coefficient fractions, the experiments include adaptive retention
of input spectral energy, motivated by Parseval. The reported training results
can favor fixed compression; this is evidence under those experiments, not a
universal rejection of inference adaptivity.

Therefore energy-retention thresholds and adaptive spectral truncation are
already prior work. Retained signal energy is distinct from hardware energy and
from the output error after channel-mixing weights. A stronger live controller
would need to account for the receiving operator and actual executable work.
The paper's Parseval argument must be interpreted with squared Fourier
magnitudes; do not copy the extracted expression without checking normalization.
