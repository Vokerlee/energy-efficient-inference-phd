# Winograd convolution with dynamic scaling and overflow compensation for reduced precision loss

- Citation key: `shahar2025winogradoverflow`.
- Inventors: Moshe Shahar; Ehud Cohen. Applicant: Huawei Technologies Co., Ltd.
- Publication: WO2025218714A1,23October2025; priority18April2024.
- Source: [original disclosure transcription](https://patents.google.com/patent/WO2025218714A1/en).
- Reviewed:2026-12-09. Focused primary-description reading around Figure4, overflow flags and pseudocode, plus claims1/5–7/10–14. Page images and implementation not independently checked.

## Mechanism and comparison boundary

Current intermediate values are compared with signed-width thresholds. The
disclosure right-shifts overflowing operands, retains shift flags/counters,
uses eight-bit arithmetic and compensates product scales with left shifts.
Figure4 describes feature/weight transform and overflow-calculation blocks.
Online overflow detection and shift metadata for quantized Winograd are
therefore already disclosed mechanisms, rather than offline-only preparation.

The inspected material describes reduced precision loss, not an independently
verified identity to an arbitrary original encoded direct operator. Scale
compensation alone cannot restore discarded low bits; exactness requires
divisibility conditions or retained corrections. Likewise, per-element shifts
must be reconciled with product reduction order. A whole-vector alternative
realization selector, its admission-domain coverage and paid bank policy are
separate comparison questions; their absence throughout the disclosure is not
established by this focused reading. Claimed accuracy and hardware efficiency
were not reproduced.
