# Novel adaptive quantization methodology for 8-bit floating-point DNN training

- Citation key: `sadi2024onlinefp8`.
- Authors: Mohammad Hassani Sadi; Chirag Sudarshan; Norbert Wehn.
- Design Automation for Embedded Systems 28, 91–110 (2024); DOI `10.1007/s10617-024-09282-2`.
- [Publisher full text](https://link.springer.com/article/10.1007/s10617-024-09282-2).
- Reviewed 14 December 2026: Sections 2–4 and 5.2–5.3 text; Algorithm 1 image, numerical tables, RTL and experiments not independently audited.

## Mechanism and boundary

A memory-controller observer estimates a median through successive histogram
refinement over four initial training epochs. A lookup selects variable FP8
bias; later writes compress and reads reconstruct. Four data categories have
separate statistics. The estimator is then clock-gated.

Hardware statistics, conversion placement and avoiding an extra observation
read are therefore prior art. Distinguish initial online estimation from a
current-group error certificate. Its memory-codec benefit does not establish
native narrow computation. Reported DRAM savings do not transfer directly to
an on-chip SRAM hierarchy. No independent reproduction is claimed.
