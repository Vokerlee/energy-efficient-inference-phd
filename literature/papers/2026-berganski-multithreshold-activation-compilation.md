# Compiling Multi-Threshold Operators for Quantized Non-Monotonic and Fine-Granular Activations in Custom-Tailored DNN Accelerators

- Citation key: `berganski2026multithreshold`.
- Authors: Christoph Berganski; Felix Jentzsch; Marco Platzner.
- Publication: arXiv:2610.21825v1,2026; preprint.
- Source: [primary full text](https://arxiv.org/html/2610.21825v1).
- Reviewed:2026-12-08; §§II–VI and evaluation limits.

## Findings and scope

An ONNX compiler absorbs quantized elementwise compositions into thresholds.
A FINN binary-search engine adds output-level remapping for non-monotonic
functions, including SiLU, and multidimensional threshold addressing.

FPGA synthesis and RTL checks compare direct hardware with graph decomposition.
Finer granularity increases parameter-memory costs; the evidence is not a
modern image/video network energy benchmark. The learning study uses LeNet/MNIST.

## Relevance and limits

This is prior art for replacing floating-point layer tails with fused threshold
operators. Threshold storage, address logic, rounding and dataflow overhead
belong in comparisons with a general vector unit. Fine granularity alone does
not imply cheap hardware.

Compilation and calibrated/learned thresholds are distinct from updating ranges
for each current activation block. The paper does not establish such an online
controller or the cost of regenerating its thresholds. Its FPGA results do not
supply systolic-array or photonic timing parameters.
