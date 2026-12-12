# Side Information Design in Zero-Error Coding for Computing

- Citation key: `charpenay2024sideinformation`.
- Authors: Nicolas Charpenay; Maël Le Treust; Aline Roumy.
- Publication: Entropy 26(4), 338, 2024; DOI 10.3390/e26040338.
- Source: [primary published text](https://www.mdpi.com/1099-4300/26/4/338).
- Reviewed: 2026-12-12. Focused Introduction and Section 2, Definitions 1–3; main rate results, algorithms and proofs not audited or reproduced.

## Established apparatus and comparison boundary

An encoder sees a source and a coarse function of the decoder's side
information; the decoder recovers a requested function with zero error.
The inspected problem trades the entropy of encoder side information against
the optimal expected prefix-code rate for finite i.i.d. sources.

The amount of useful prior knowledge about a future consumer is therefore
already a subject of coding theory. ISA hints or context-aware decoding do
not create a new general principle. Fixed-width retained state, worst-case
latency, acquisition arithmetic and physical service require explicit transfer
arguments. Entropy is not directly the runtime price of obtaining a hint.
The full-support and other assumptions of the later rate results must not be
silently inferred for neural tensors. The introduction points to separate
maximal-distortion and network-function coding work; those proofs were not
inspected in this reading.
