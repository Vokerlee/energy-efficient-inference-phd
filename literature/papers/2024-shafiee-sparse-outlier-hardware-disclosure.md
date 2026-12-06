# System and method for handling processing with sparse weights and outliers

- Citation key: `shafiee2024sparseoutlier`.
- Inventors: Ali Shafiee Ardestani; Hamzah Ahmed Ali Abdelaziz; Ardavan Pedram; Joseph H. Hassoun.
- Source type/version: patent disclosure EP4394660A1; published 3 July 2024; priority date 13 December 2022.
- Source: [disclosure and claims](https://patents.google.com/patent/EP4394660A1/en).
- Reviewed: 2026-12-06. Status: **full-text focused reading**.
- Reading focus: description of Figures 1A–1E and 3A–3F; claims concerning LOW/HIGH products, residue buffering and shared multiplication.

## Mechanism and comparison boundary

Dedicated narrow row multipliers handle activation LOW parts. A shared
multiplier processes sparse HIGH parts; excess outliers enter a residue buffer.
Shifters and adder trees combine the parts. A separate path supports structured
weight sparsity through weight/metadata selection. Thus sparse activation
extension, shared correction and structured sparsity are already disclosed
together in hardware.

This is a close technical comparator for avoiding a second dense matrix pass.
Its shared HIGH multiplication and overflow buffering differ from a proposed
restricted [-255, 255] activation format with conditional upper-product-byte
addition in each resident-weight PE. That narrower distinction alone establishes
neither novelty nor practical value; compare native wider MACs, signedness,
buffering, metadata service and area/timing costs.

This disclosure is not a peer-reviewed performance evaluation or measured
energy result. The examined text also does not establish a complete live FP32
range-to-quantizer controller. No legal scope or validity conclusion is drawn.
