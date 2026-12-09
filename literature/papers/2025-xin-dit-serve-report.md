# DiT-Serve and DeepCoder: Enabling Video and Code Generation at Scale — Chapter 3

- Citation key: `xin2025ditserve`.
- Author: Rachel Xin.
- Publication: UC Berkeley technical report UCB/EECS-2025-46, 9 May 2025.
- Source: [primary report](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2025/Archive/EECS-2025-46.pdf).
- Reviewed: 2026-12-09. **Focused primary reading**, Chapter 3.2 and evaluation setup in 3.3. Other chapters and implementation not reviewed.

## Mechanism and limits

Denoising-step calls from independent request coroutines enter a shared
scheduler. Continuous batching admits and retires requests between steps.
The priority estimate multiplies remaining denoising steps by sequence length.
Brick Attention handles heterogeneous context lengths with separate GPU rings.

This establishes a concrete serving comparator for cross-request scheduling.
The report does not instantiate a precision-bank controller or a fixed-SRAM
matrix-unit cost model in the inspected sections. Such missing coverage alone
does not establish novelty for another scheduler.

The cited DiT-Serve manuscript is listed as in preparation in this report;
this review identifies the accessible technical report rather than assigning
its results to an uninspected later paper. Reported serving improvements do
not establish accelerator energy savings or arithmetic identity after batching.
