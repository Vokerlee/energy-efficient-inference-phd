# Why Do Some Inputs Break Low-Bit LLM Quantization?

- Citation key: `chang2025inputerrors`.
- Authors: Ting-Yun Chang; Muru Zhang; Jesse Thomason; Robin Jia.
- Publication: EMNLP 2025, pages 3410–3429; DOI 10.18653/v1/2025.emnlp-main.168.
- Sources: [proceedings](https://aclanthology.org/2025.emnlp-main.168/); [PDF](https://aclanthology.org/2025.emnlp-main.168.pdf).
- Reviewed: 2026-12-03. **Focused full-text reading**, Sections 5.1–6.2 and 9, equations 1–2, Figure 1 and Table 4. Artifact not executed.

## Mechanism and relevance

Studies input-specific failures of 3–4-bit weight-only LLM quantization. Smaller
residual magnitudes correlate with larger errors; normalization and learned
coordinate gains explain an observed reversal of relative magnitudes. Activation
patching identifies sensitive components but uses clean full-precision values.

The reported mean correlation 0.82 is between quantization methods' errors,
not residual magnitude and error. The latter relationship is negative in the
reported upper layers.

## Transfer boundary

Residual sensitivity and normalization-mediated error effects are prior art.
This paper supplies no lightweight live activation-precision controller or
target hardware cost. Its learned-gain explanation cannot be assumed for
non-affine normalization; that architectural distinction needs an explicit
comparison. Diagnostic clean-activation patching is not a free runtime input.
