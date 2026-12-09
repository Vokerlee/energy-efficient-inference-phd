# Bus-Invert Coding for Low-Power I/O

- Citation key: `stan1995businvert`.
- Authors: Mircea R. Stan; Wayne P. Burleson.
- Publication: IEEE Transactions on Very Large Scale Integration Systems 3(1), pp. 49–58, 1995.
- Source: [primary manuscript](https://www.eng.auburn.edu/~vagrawal/COURSE/E6270_Fall07/PROJECT/JIANG/StanTVLSI95-BusInvertCoding.pdf).
- Reviewed: 2026-12-09; focused primary Sections II and III.A–III.C. Circuit results not reproduced.

## Mechanism and comparison scope

Transmits a word or its complement using a redundant inversion bit to lower
switching. The paper distinguishes capacitances, internal codec overhead,
average activity and peak activity. Section III discusses diminishing
average benefit as bus width grows and partitioning into narrower buses.

Dynamic polarity choice and the granularity tradeoff are established, rather
than new activation-quantization mechanisms. The random-data analysis is not
a neural-activation trace or a whole-accelerator energy prediction.

An encoding consumed directly by a numerical operator has additional arithmetic
obligations. This source does not establish that affine compensation commutes
with zero-value MAC bypass, nor that omitting a decoder is automatically cheaper.
Those questions require an explicit operator interface and paid implementation.
