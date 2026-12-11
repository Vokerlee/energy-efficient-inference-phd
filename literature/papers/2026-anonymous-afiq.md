# Activation Function Informed Quantization

- Citation key: `anonymous2026afiq`.
- Version reviewed: anonymous ICLR 2026 submission, forum `zxAPHZNFt8`; final publication status and author identity not verified.
- Sources: [primary forum](https://openreview.net/forum?id=zxAPHZNFt8); [indexed primary PDF](https://openreview.net/pdf/2630cb7eb675a294367868def0faabb63172a7ad.pdf).
- Reviewed: 2026-12-11. **Primary-indexed excerpts only**: abstract, Sections 3.2, 4 and 6.3–7. Direct PDF access returned a browser challenge; complete method, proofs and artifacts remain unread.

## Reported mechanism and comparison boundary

Uses small negative-input activation derivatives to motivate selective
low-precision linear computation. Partial-product sampling on one calibration
example identifies channels reused for subsequent inference. The indexed
text describes ViT W4A4, LLM W8A8 and mixed-precision CUDA execution.

Activation-dependent error attenuation is therefore explicit prior, including
compute-bound motivation. A derivative heuristic does not alone establish
an interval-wide nonlinear error bound. Compare live observations, calibrated
channel decisions, gated-product errors and physical grouping separately.
Indexed excerpts do not establish a current-row certified controller or its
absence from every unexamined section. No speed or quality result was reproduced.
