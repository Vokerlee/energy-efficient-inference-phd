# Lossless Data Compression

- Citation key `ccsds2020lossless`.
- Consultative Committee for Space Data Systems. [CCSDS 121.0-B-3](https://ccsds.org/wp-content/uploads/gravity_forms/5-448e85c647331d9cbaf66c096458bdd5/2025/01/121x0b3.pdf), August 2020.
- Reading scope. Fundamental sequence and split-sample rules in Section 3, particularly 3.3.1.

## Role

The Rice family represents higher bits with a unary sequence and sends lower bits separately. A short remainder and a unary length are established mechanisms.

The [sequential scale layout](../../notes/core/when-four-bits-can-include-the-scales.pdf) uses distance from two adjacent predicted indices, a side bit and a capped escape. It does not claim standard compliance. The relevant comparison is how a sequence of lengths fits reserved frame slots including the predictor and restart state.
