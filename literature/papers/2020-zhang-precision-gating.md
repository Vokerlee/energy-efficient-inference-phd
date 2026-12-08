# Precision Gating: Improving Neural Network Efficiency with Dynamic Dual-Precision Activations

- Citation key: `zhang2020precisiongating`.
- Authors: Yichi Zhang; Ritchie Zhao; Weizhe Hua; Nayun Xu; G. Edward Suh; Zhiru Zhang.
- Publication: ICLR 2020; arXiv 2002.07136v2, 29 May 2020.
- Sources: [record](https://arxiv.org/abs/2002.07136v2); [full text](https://arxiv.org/pdf/2002.07136v2).
- Reviewed: 2026-12-08. **Full-text focused reading**, Sections 3.1–3.4 and 4.3. Results not reproduced.

## Mechanism

Split activation integers into high and low bits. Compute the high-bit product,
then refine selected output elements with the low-bit product while reusing
high-bit results. Per-layer, per-channel thresholds are learned jointly with
weights; CNN experiments also use learned PACT clipping. Runtime decisions
therefore coexist with model preparation.

## Comparison boundary

Conditional precision and partial-product reuse are established. The gate uses
high-product magnitude, rather than a sampled measurement of omitted-product
error. This difference alone does not establish a new controller.

Section 4.3 evaluates a CPU sampled-dense-dense-multiplication kernel. Dedicated
accelerator benefits are estimates; GPU and accelerator deployment remain future
work. Do not equate algorithmic bit counts with measured chip energy.

For fixed-array transfer, price retained low bits, sparse refinement scheduling,
output masks and weight delivery. A separately launched error-checking product
cannot be treated as free because it is called monitoring.
