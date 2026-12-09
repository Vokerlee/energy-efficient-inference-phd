# Quantization with Guaranteed Floating-Point Neural Network Classifications

- Citation key: `kabaha2025compaqt`.
- Authors: Anan Kabaha; Dana Drachsler Cohen.
- Publication: 2025; DOI `10.1145/3763118`.
- Source: [publisher](https://doi.org/10.1145/3763118).
- Author full text: [PDF](https://ddana.net.technion.ac.il/files/2025/08/CoMPAQt.pdf).
- Reviewed: 2026-12-10; refreshed from the 23 November focused review. Reading focus: Sections 3–5, Algorithm 2 and indexed primary Algorithm 4 (Continuous APR). Direct PDF access is intermittent. No reproduction.

## Mechanism and comparison boundary

MILP-based analysis prepares class/precision-specific confidence bounds. Online
adaptive precision refinement accepts a sufficiently confident classification
or evaluates another precision, ultimately using the reference network.
Continuous APR also retains a precision state between inputs and updates it
using current confidence and the prepared bounds.

Thus formal preparation can coexist with genuine online, stateful decisions;
this is not an offline-only algorithm or a new discovery for this repository.
The guarantee concerns classification consistency under the encoded network
semantics. Real-valued neuron expressions and explicit quantization do not
establish bit-accurate accelerator arithmetic or diffusion output quality.
Compare solver preparation, repeated inference, fallback and retained state.
Synthesizing a policy from current internal activation statistics is a distinct
question, whose novelty and practical cost remain to be established.
