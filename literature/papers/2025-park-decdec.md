# DecDEC: A Systems Approach to Advancing Low-Bit LLM Quantization

- Citation key: `park2025decdec`.
- Authors: Yeonhong Park; Jake Hyun; Hojoon Kim; Jae W. Lee.
- Publication: OSDI 2025, pages803–819.
- Sources: [official proceedings record](https://www.usenix.org/conference/osdi25/presentation/park-yeonhong), [primary paper](https://www.usenix.org/system/files/osdi25-park-yeonhong.pdf).
- Reviewed: 2026-12-03. Status: **full-text focused reading**.
- Reading focus: Sections3–4 and5.5; activation selection, prepared residual representation, transfer/compute overlap and applicability limits. No reproduction.

## Mechanism and relevance

A GPU-resident base model is corrected using quantized weight residuals in CPU
memory. Current activations select residual channels online. Approximate Top-K
uses calibrated buckets; compensation settings are tuned per model/device.
Zero-copy reads and fused correction overlap with the base GEMV. This is prior
art for selective refinement and transfer, rather than activation-width selection.

## Transfer limits

Sections4.3 and5.5 rely on memory-bound GEMV leaving compute resources available.
An L1-bound base kernel exposes correction contention. A compute-bound array
therefore needs separate accounting for selection, transfers, extra products,
resource sharing and calibration; hidden correction work cannot be assumed.
