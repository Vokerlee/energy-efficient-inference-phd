# Activation Density based Mixed-Precision Quantization for Energy Efficient Neural Networks

- Citation key: `vasquez2021activationdensity`.
- Authors: Karina Vasquez; Yeshwanth Venkatesha; Abhiroop Bhattacharjee; Abhishek Moitra; Priyadarshini Panda.
- Source: [primary paper, sectionsII-C/III](https://arxiv.org/pdf/2101.04354), arXiv2101.04354v1; DATE conference noted by the authors.
- Reviewed2026-12-07: method and hardware-evaluation scope; no implementation/results reproduced.

## Mechanism, relevance and limits

Activation density is the nonzero fraction measured over training activations. Once layer densities stabilize, Equation3 multiplies the initial precision by density and rounds to choose layer widths; training then continues with quantized activations and weights. Density-guided pruning is also evaluated. These choices occur during training, rather than independently selecting precision from each current inference row.

The PIM comparison supports discrete2/4/8/16-bit modes with shift-add processing, rounding unsupported requested widths upward. The paper explicitly contrasts hardware-specific estimates with idealized MAC/bit and memory accounting, which can exaggerate mixed-precision benefits.

This is prior art for combining activation statistics, precision, pruning and hardware energy analysis. It does not establish that our live sparse-HIGH degree is a new idea, nor that it is equivalent to activation-zero density. ReLU-era network results and PIM energy cannot be transferred directly to transformed generative activations, fixed K256/N128 arrays or their data paths. A distinct online mechanism still needs measured utility and realistic service/traffic costs.
