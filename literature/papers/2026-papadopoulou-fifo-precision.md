# Hardware-Assisted Dynamic Quantization for Low-Power DNN Inference on Edge FPGAs

- Citation key: `papadopoulou2026fifoprecision`.
- Authors: Marina Papadopoulou; Michael Dossis.
- Publication: Electronics 15(20), 4787, 17 October 2026.
- [Primary text](https://www.mdpi.com/2079-9292/15/20/4787); DOI 10.3390/electronics15204787.
- Reviewed: 2026-12-09; focused Sections 3.1, 3.3, 4.2 and 5.1–5.3, Tables 1–4. No reproduction.

## Mechanism and evidence boundary

FIFO occupancy selects frame-level precision through a hardware finite state
machine. Accuracy and queue behavior use quantize/dequantize co-simulation;
synthesis measures the isolated
controller. Three LUTs/one FF therefore do not price the FIFO, MACs or complete
inference system. Section 3.1 prepares scales, whereas 4.2 describes dynamic
scaling; their implementation correspondence remains unclear.

Table 2's displayed mode fractions and accuracies yield 94.16872%, rather than
its stated 94.35% aggregate. This is a table-consistency issue, not a reproduced
accuracy result. RTL is available on request. The source establishes congestion-
driven control, not a validated activation-range/error-budget selector or our
hardware's energy benefit.
