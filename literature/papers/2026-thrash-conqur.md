# ConQuR: Corner Aligned Activation Quantization via Optimized Rotations for LLMs

- Chayne Thrash, Ali Abbasi and Soheil Kolouri; arXiv:2605.10793v3, revised 5 December 2026.
- Citation key: `thrash2026conqur`.
- [Primary version inspected](https://arxiv.org/pdf/2605.10793v3).
- Focused reading, 15 December 2026: abstract and Appendix B, symmetric-quantizer equations (4)–(5). Main algorithms, asymmetric derivation and experiments not audited or reproduced.

## Relevant scope

The paper calibrates rotations using a corner-alignment objective. Appendix B
bounds uniform symmetric quantization error through amax and a max-to-energy
ratio. This is an existing deterministic SQNR baseline.

Calibration performed as samples arrive is distinct from autonomous runtime
precision selection. Source-error bounds also require a separate argument
before they become receiving-product or network-quality guarantees.
