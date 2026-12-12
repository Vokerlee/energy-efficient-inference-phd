# SPEAR: A System for Post-Quantization Error-Adaptive Recovery Enabling Efficient Low-Bit LLM Serving

- Citation key: `liu2026spear`.
- Authors: Hongyuan Liu; Yawei Li; Zhiqiang Que; Qinli Yang; Junming Shao; Guosheng Hu.
- Version: arXiv2606.11244v1,4June2026; preprint.
- Source: [primary paper](https://arxiv.org/html/2606.11244v1).
- Reviewed: 2026-12-12; focused Sections3–4.2 and AppendixB.1–B.2; setup5.1 checked. Not reproduced.

## Mechanism and comparison boundary

A trained low-rank compensator modulates its projected coordinates through
an input-dependent nonlinear gate. Module placement uses prepared sensitivity
and deployment-cost diagnostics. Self-generated calibration data still require
reference-model inference and optimization.

The displayed gate is evaluated after the low-rank input projection; modulation
is not a certificate permitting that projection to be omitted. Likewise,
selective module placement differs from per-input branch skipping.

Deployment distinguishes compute-bound prefill from memory-bound decode and
uses different fusion paths. Nonlinear gating requires globally reduced
low-rank coordinates in tensor-parallel execution; local partials are not
interchangeable with complete inputs.

Dynamic compensation and deployment-aware fusion already have concrete prior
art. A hardware skipping proposal must establish its own available observations,
error contract and net saved work against this stronger baseline. Reported
LLM GPU performance does not establish systolic energy or diffusion quality.
