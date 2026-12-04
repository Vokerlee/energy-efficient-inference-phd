# MINT: Dynamic-Precision CNN Inference with MSDF Digit-Serial Arithmetic on FPGA

- Citation key: `usman2026mint`.
- Authors: Muhammad Usman; Malik Zohaib Nisar; Florian Aschauer; Dorit Merhof.
- Publication: arXiv:2606.31514v1, 2026; authors report SOCC acceptance.
- Source: [primary text](https://arxiv.org/html/2606.31514v1).
- Reviewed: 2026-12-04. Status: **full-text focused reading**.
- Reading focus: §§3.1–3.4, 4 and 6; Algorithm1 and Table3.

## Mechanism and relevance

Most-significant-digit-first arithmetic permits precision-dependent termination.
The nine-tap inner-product model costs `2P+10` cycles for precision `P`.
This provides a concrete alternative to assuming throughput scales directly
with operand width.

## Decision timing and limits

Algorithm1 profiles single-layer accuracy, then evaluates the complete network
after each proposed layer-precision change. That is a prepared layer map;
it does not establish a current-vector error/statistics selector.

The evaluation combines FP32-accumulating quantization emulation, PE synthesis
and switching activity with an extrapolated array model. Non-matrix latencies,
utilization and power assumptions require separate accounting. A digit-serial
termination contract cannot be assigned unchanged to a parallel systolic array.
