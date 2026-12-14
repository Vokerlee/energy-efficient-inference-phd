# Deciding Scale Placement in MXFP4 Dot Products with Integer Arithmetic

- Citation key: `vinayakumar2026scaleplacement`.
- Author: Shreyas Vinayakumar.
- Publication: arXiv preprint `2610.29445v1`, 21 October 2026; no venue acceptance established.
- Primary source: [versioned full text](https://arxiv.org/html/2610.29445v1).
- Focused reading, 2026-12-14: Sections 2–4, 6.1–6.3 and 8; no reproduction or mechanized-proof audit.

## Established result and relevance

Derives guarded equivalence between direct and hoisted MXFP4 scale placement
using integer semantics. The scale-only guard depends on the reduction tree;
an MLIR prototype supports static and runtime checks. Cheap guarded scale
placement is therefore prior art.

## Transfer limits

The model uses separate binary32 operations, nearest-even rounding and gradual
underflow. Its exactness argument does not extend directly to MXFP8; changed
accumulation semantics require a new argument. Block-local equivalence needs
matching outer accumulation. Distinguish this rounded scale-product program
from the RISC-V draft's internal exponent application.
