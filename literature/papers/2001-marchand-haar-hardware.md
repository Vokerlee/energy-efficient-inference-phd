# Method and apparatus for high speed Haar transforms

- Citation key: `marchand2001haarhardware`.
- Authors: J. F. Philippe Marchand.
- Publication: Technical patent disclosureUS6236761B1,2001; priority1998.
- Source: [primary text](https://patents.google.com/patent/US6236761B1/en).
- Reviewed:2026-12-04. Focused technical description reading around Figures12–16 and the normalization/quantization discussion.

## Mechanism and transfer boundary

The disclosure describes cascaded2x2 add/subtract Haar cells, local registers and pipelined multilevel processing. It explicitly considers normalization by a one-bit right shift and discusses word growth, truncation and hardware resources.

This is prior art for inexpensive normalization and transform pipelines. Discarding an integer least-significant bit is lossy and does not prove IEEEFP32 rescaling equivalence. Historical resource/clock descriptions cannot be transferred to a modern N128 vector path. Compare actual registers, input cadence, routing and numerical rules; a multiplier-free transform alone is not a new inference optimization.
