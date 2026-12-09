# Mitigating Quantization Errors Due to Activation Spikes in Gated Linear Unit-Based Large Language Models

- Citation key: `yang2025gluspikes`.
- Authors: Jaewoo Yang; Hayun Kim; Junyung Ji; Younghoon Kim.
- Publication: Future Internet 17(4), 185, 2025.
- Source: [published primary text](https://www.mdpi.com/1999-5903/17/4/185).
- Reviewed: 2026-12-09. **Focused full-text reading**: Sections 3–4 and experimental setup; measurements not reproduced.

## Mechanism and boundary

Studies excessive activations entering GLU down-projections. QFeM scores
modules using max-to-median token scales from calibration data, then selects
a threshold using calibration perplexity and leaves selected activations
unquantized. QFeP prepares a prefix KV state to move token-associated spikes
outside later quantized decoding. These prepared decisions can coexist with
runtime scales; they are not autonomous per-input hardware admission.

Thus GLU amplification, selective exclusion and per-module mixed precision
are established comparisons. Observing difficult gated inputs in another
model is not a new general mechanism. Conversely, these causal-language-prefix
assumptions do not establish the same spatial GLUMBConv behavior. Our saved
local errors do not identify their cause or prove a matching spike pattern.
Any proposed current-group detector must pay for its statistics, compare
fine-grained quantization and validate downstream quality separately.
