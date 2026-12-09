# SIMD-CP: SIMD with Redundant Bits Compression and Mixed-Precision Packing for Quantized DNNs

- Citation key: `kaneko2026simdcp`.
- Authors: Hayata Kaneko; Ryuto Ishibashi; Lin Meng.
- Publication: ACM Transactions on Embedded Computing Systems 25(1), article 15 (2026).
- Sources: [publisher](https://doi.org/10.1145/3771939); [bibliographic record](https://dblp.org/rec/journals/tecs/KanekoIM26); [accessible abstract](https://paperity.org/p/376816869/simd-cp-simd-with-redundant-bits-compression-and-mixed-precision-packing-for-quantized).
- Reading: publisher-indexed abstract and §§4.1, 4.4–4.5 excerpts, 2026-12-09.
  Direct publisher/PDF opening failed; complete encoding/control sections unread.

## Mechanism and relevance

Adds tagged vector loads carrying precision metadata and packing dot-product
instructions that exploit operand widths. This is a concrete comparator for
ISA-assisted variable precision, packing and zero skipping.

## Evidence and comparison limits

Experiments integrate the extension into a RISC-V core and evaluate FPGA cost
and quantized layers/applications. Application preparation includes magnitude
selection of mixed-precision weights or tokens; the presence of live width
detection must not be described as entirely offline. Random layer operands and
trained application results are distinct evidence.

The excerpts do not establish exact future-scale BF16 query conversion or its
absence from the full mechanism. Neither the title nor a shared packing idea
closes every adaptive-memory problem. Detailed load scheduling and encoder
costs remain unverified here; no reported result was reproduced.
