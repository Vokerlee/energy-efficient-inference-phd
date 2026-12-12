# OneComp: One-Line Revolution for Generative AI Model Compression

- Citation key: `ichikawa2026onecomp`.
- Authors: Yuma Ichikawa et al.
- Version: arXiv:2603.28845v1, posted 30 March 2026; manuscript dated 31 March.
- Source: [primary text](https://arxiv.org/html/2603.28845v1).
- Reviewed: 2026-12-12. Focused Sections 3.1, 4.1, 4.3–4.5; results unreproduced.

## Mechanism and comparison boundary

Primarily weight-only PTQ. AutoBit preplans module precisions under a memory
budget; JointQ jointly updates stored codes/scales using calibration
reconstruction. QEP and block compensation address propagated errors.

This is preparation, not a current-input hardware selector. Global PTQ/MDBF
include planned work. No artifact was reproduced; claimed progression is not
a universal quality guarantee. Joint scale fitting and resource-aware
pipelines are established comparators for a more specific online method.
