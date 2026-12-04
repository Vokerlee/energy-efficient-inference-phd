# Towards A Reconfigurable Systolic Array with Multi-Level Packing for Transformers

- Citation key: `zhao2023multilevelpacking`.
- Authors: Tiandong Zhao; Siyuan Miao; Jialin Cao; Shaoqiang Lu; Jun Qiu; Xiao Shi; Kun Wang; Lei He.
- Publication: ASSYST workshop at ISCA, 2023; ongoing-work manuscript.
- Sources: [named workshop copy](https://openreview.net/pdf?id=ymfPxccNUZ); [accessible anonymous copy](https://openreview.net/references/pdf?id=wf7ARhznH1).
- Reviewed: 2026-12-04. Status: **full-text focused reading**.
- Reading focus: Sections II–IV in the accessible copy; named-copy indexed metadata. Direct named PDF access currently returns a browser challenge.

## Mechanism and relevance

Reconfigurable columns pack operators or attention stages. Separate WS/OS modes,
head-level pipelines, mask packing and dynamic-programming decisions address
shape mismatch and bubbles. Packing is constrained by memory pressure.

These are direct precedents for array partitioning and head packing, not new
merely when applied to inference hardware.

## Evidence and limits

The U200 design reports RTL-simulated latency and normalized comparisons.
Its variable-length NLP workloads and causal masks do not establish benefit
on dense visual attention. Independent outputs, reduced precision and a fixed
output-byte budget require separate numerical, routing and cost checks.
