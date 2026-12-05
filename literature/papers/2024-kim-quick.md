# QUICK: quantization-aware interleaving

- Citation key: `kim2024quick`.
- Authors: Taesu Kim, Jongho Lee, Daehyun Ahn, Sarang Kim, Jiwoong Choi, Minkyu Kim, Hyungjun Kim.
- Source: [arXiv2402.10076v1](https://arxiv.org/abs/2402.10076).
- **Focused primary reading:** Sections2.3 and3,2026-12-06. No reproduction.

## Mechanism and relevance

QUICK rearranges static quantized weights offline so direct register loads
provide the fragments required by the matrix instruction. It bypasses
shared-memory writeback of dequantized weights and the subsequent ldmatrix.
A second interleaving matches the dequantizer's element order. Reduced shared
memory pressure also permits different tile sizes.

This is an established quantization/layout co-design comparator. Bank conflicts
and representation expansion cannot be priced from compressed bytes alone.
The inspected route uses weight-only four-bit quantization. It does not
construct newly produced activation blocks or schedule their live scale
metadata. Our activation format must charge the writer, readiness and finite
ports; offline weight preparation cannot be assumed free for current inputs.
GPU results do not establish another accelerator's timing or energy.
