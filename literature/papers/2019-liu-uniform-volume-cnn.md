# A Uniform Architecture Design for Accelerating 2D and 3D CNNs on FPGAs

- Citation key `liu2019uniformvolume`.
- Zhiqiang Liu, Paul Chow, Jinwei Xu, Jingfei Jiang, Yong Dou and Jie Zhou. [Electronics 8(1), 65](https://doi.org/10.3390/electronics8010065), 2019.
- Reading scope. [Article text](https://pdfs.semanticscholar.org/c062/0419bec2dc19fb21ad8cd5906e97ac1ee88c.pdf), opening motivation, comparison with three-dimensional Winograd and discussion of temporal accumulation. No independent hardware reproduction.

## Relevant mechanism

A volume convolution can accumulate contributions of spatial convolutions across time. This makes reuse of a spatial architecture a direct competitor to a dedicated three-axis transform. The paper distinguishes earlier three-dimensional Winograd work from its own architecture.

## Boundary of the comparison

Our [return layout](../../notes/core/a-four-destination-inverse-for-volume-filtering.tex) assumes a particular three-axis inverse and a fixed product order. It prices the number of accumulator destinations and compares a stored spatial queue. It does not show dominance over every implementation that decomposes a volume into spatial calls.
