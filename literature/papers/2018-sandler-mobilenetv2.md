# MobileNetV2: Inverted Residuals and Linear Bottlenecks

- Citation key: `sandler2018mobilenetv2`.
- Mark Sandler, Andrew Howard, Menglong Zhu, Andrey Zhmoginov
  and Liang-Chieh Chen, CVPR 2018.
- [Primary text](https://arxiv.org/pdf/1801.04381#page=5).
  Focused reading of Table 2 and its surrounding description,
  26 December 2026.

## Projection and predecessor

At resolution 224 the final bottleneck takes 160 channels through
an expansion by six to a linear 320-channel output. The next
pointwise convolution produces 1280 channels at 7 by 7 positions
before spatial pooling. The two projections can compete for the
same matrix path. A long reduction in the graph does not imply
a free matrix unit.

The table establishes a shape. The [realization and input](2026-timm-mobile-trace.md)
are distinct evidence. The paper does not specify the four INT4
scale choices, the proposed instruction shape or a measured
overlap window.
