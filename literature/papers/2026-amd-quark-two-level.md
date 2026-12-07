# AMD Quark: Two Level Quantization Formats (MX4, MX6, MX9: shared Microexponents)

- Citation key: `amd2026twolevel`.
- Authors: AMD.
- Source: [2026 primary text](https://quark.docs.amd.com/latest/pytorch/adv_two_level.html).
- Reading: official Quark0.13 documentation §§Two-level Quantization through Hardware Mapping on2026-12-07; page updated2026-11-23; implementation not run.

## Mechanism and comparison boundary

Quark documents MX6/MX9 through quark.torch. For MX9, an eight-bit block scale covers16 values and one extra exponent bit covers each pair. The block maximum exponent and pair comparisons choose these scales. The storage formula includes sign, mantissa and both levels of metadata.

This provides an implementation-facing comparator for cheap range observation and exponent selection. It is not ordinary INT9 with one K256 scale. Shifts inside a dot reduction require compatible arithmetic or additional decomposition. The documentation and hardware-emulation interface do not demonstrate native execution on a particular systolic or photonic multiplier. Measure physical packing and scale placement separately from logical bit counts.
