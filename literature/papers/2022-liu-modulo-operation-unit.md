# Modulo operation unit

- Citation key: `liu2022modulounit`.
- Inventors: Zhi-Gang Liu; Matthew Mattina.
- Document: US11507813B2, published 2022-11-22; Arm; priority 2020-06-01.
- Source: [technical disclosure](https://patents.google.com/patent/US11507813B2/en).
- Reviewed: 2026-12-09. Focused primary reading of Equations 6–10, Figure 7 description and the worked positive/negative cases; circuit images and measured silicon not audited.

## Mechanism and comparison boundary

Describes hardware modulo stages using shifts, comparisons, subtraction and
multiplexing, with RNS-Winograd as an application. A worked configuration has
nine logical stages. The arithmetic discussion includes INT8 vector
multiply-add followed by reduction.

Cheap specialized modulo hardware is therefore existing disclosure. Counting
every reduction as generic division is not a fair hardware baseline. Conversely,
logical stages do not establish clock latency or throughput, and the worked
operand range cannot automatically certify a wide INT32 inverse-transform
result. Input range, signed normalization, stage widths, port rates and
hardware costs need explicit accounting for a transferred implementation.
No circuit, acceleration result or legal conclusion was reproduced.
