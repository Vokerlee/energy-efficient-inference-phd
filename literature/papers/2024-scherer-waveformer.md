# Work In Progress: Linear Transformers for TinyML

- Citation key: `scherer2024waveformer`.
- Authors: Moritz Scherer; Cristian Cioflan; Michele Magno; Luca Benini.
- Publication: DATE 2024 work-in-progress paper, two pages.
- Source: [official proceedings PDF](https://past.date-conference.com/proceedings-archive/2024/DATA/482_pdf_upload.pdf).
- Reviewed: 2026-12-09. **Focused full-text reading**: Section II, Equation 1 and Section III; training/export results not reproduced.

## Mechanism and comparison boundary

WaveFormer combines convolutional projections and linear cross-attention for
keyword spotting. Its integer normalization scales numerator and denominator
together, including the stabilizing constant, so that denominator quantization
does not remove that constant. Quantization-aware retraining uses percentile
clipping; the paper contrasts it with divergent max/min clipping.

Integer linear attention and explicit protection against a quantized zero
denominator are therefore established comparators. This trained MCU-oriented
method is not a demonstrated calibration-free runtime bit selector or an
image-generation result. The work-in-progress scope and changed/trained model
must remain explicit when comparing it with an unchanged diffusion checkpoint.
