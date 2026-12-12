# Calculating data compression parameters

- Citation key: `idelbayev2026compressionparameters`.
- Inventors: Yerlan Idelbayev; Pavlo Molchanov; Hongxu Danny Yin; Maying Shen; Jose Manuel Alvarez Lopez.
- Document: US12762751B2, 13 October 2026. Record also links the earlier US20220156982A1 publication of 19 May 2022.
- Source: [primary document](https://patents.google.com/patent/US12762751B2/en).
- Reviewed: 2026-12-12, focused “Quantization Using a Scalable Codebook”, equations 2–5 and descriptions of Figures 8A–8B. Technical comparison only; implementation not reproduced.

## Mechanism and comparison boundary

For fixed code assignments, equation 4 solves the scale by a ratio of
source–code cross-products and code squares. The described search enumerates
assignment regions to select a global scaled-codebook optimum; the text
includes neural inputs, outputs and weights.

Thus fixed-code least-squares scale fitting is established technical material,
including neural-data use. The disclosed search does not by itself establish
a one-pass live hardware budget or a receiver-output guarantee. A distinct
runtime design must specify these properties, not claim the fitting identity
as new. No legal scope or freedom-to-operate conclusion is drawn here.
