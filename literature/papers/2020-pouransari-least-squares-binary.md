# Least squares binary quantization of neural networks

- Citation key: `pouransari2020lsbinary`.
- Authors: Hadi Pouransari; Zhucheng Tu; Oncel Tuzel.
- Version reviewed: arXiv:2001.02786v2, 23 March 2020; a later v3 exists.
- Source: [primary text](https://arxiv.org/html/2001.02786v2).
- Reviewed: 2026-12-12, focused Sections 3.1–3.2 and 4–5.1. Results not reproduced.

## Mechanism and comparison boundary

Derives least-squares scaled binary quantizers and a residual-based greedy
variant. The one-bit scale is the current mean absolute value. Training uses
observed activation statistics; inference instead uses stored running-average
scalars. Its angle diagnostic does not establish receiver-output error.

Data-dependent scale fitting and quantization-residual decompositions are
therefore established ingredients. A live multibit decoder would need a
specific observation, reconstruction and cost advantage; replacing a stored
scale with a current one alone does not establish that advantage.
