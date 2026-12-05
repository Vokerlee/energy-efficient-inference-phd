# Residue number system in a photonic matrix accelerator

- Citation key: `hein2023photonicrns`.
- Inventors: Eric Hein; Ayon Basumallik; Nicholas C. Harris; Darius Bunandar; Cansu Demirkiran.
- Document: US11836466B2, published 5 December 2023; priority listed 7 December 2020; Lightmatter.
- Source: [technical disclosure](https://patents.google.com/patent/US11836466B2/en).
- Reviewed: 2026-12-05. Reading status: **focused definitions and passages on residue-vector products, positional/residue digits, conversion precision and transform-domain multiplication**. No prototype reproduction or patent-law assessment.

## Mechanism and comparison boundary

The disclosure represents vector operations using multiple residue domains on a photonic processor. It also discusses positional/residue digits, reconstruction/overflow and conversion precision. The transform discussion explicitly includes Winograd before matrix multiplication. Thus photonics plus residue arithmetic or transform-domain products is existing technical disclosure, not a sufficient novelty claim.

This does not validate any selected tile/modulus combination, real conversion cost or a live activation-dependent residue-count policy. Exact signed reconstruction needs a sufficient combined range; each modular transform also needs valid coefficient inverses. Compare a proposed dynamic extension with actual disclosure and charge all residue products, DAC/ADC, prepared weights and reconstruction. Do not equate its optional transforms with a demonstrated generative-inference pipeline.
