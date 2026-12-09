# Streaming Accuracy: Characterizing Early Termination in Stochastic Computing

- Citation key: `hsiao2022streamingaccuracy`.
- Authors: Hsuan Hsiao; Joshua San Miguel; Jason Anderson.
- Venue: ASP-DAC 2022, pp. 320–325.
- Source: [author PDF](https://jsm.ece.wisc.edu/docs/hsiao-aspdac2022.pdf).
- Reviewed: 2026-12-09. **Focused primary reading**, §§III–V. Hardware results not reproduced.

## Mechanism and limits

Streaming accuracy evaluates finite streams at arbitrary termination positions.
The proposed generator adds the encoded magnitude to a phase initialized at
half the stream length, emitting overflow bits. An arbitrary-length variant
replaces power-of-two overflow with comparison and subtraction.

Section IV-B explicitly distinguishes accurate individual prefixes from
independence between streams: improving one property can worsen the other.
The multiplier implementation therefore matters alongside its generators.

Balanced pulse generation and application-independent prefix characterization
are prior art. A thermometer activation feeding a conditional or freely running
weight generator must be analyzed under that particular pairing. Neither this
paper's prefix metric nor a marginal stream error alone supplies a complete
matrix-output or network-accuracy guarantee.
