# OCP Microscaling Formats specification v1.0

- Citation key: `ocp2023mxspec`.
- Organization: Open Compute Project; September2023, version1.0.
- Source: [official specification](https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf/).
- **Focused primary reading:** Sections4,5.1 and5.2,2026-12-06; Sections5.1,5.3.4 and5.4.1 refreshed2026-12-14. No implementation reproduced.

## Numeric format versus memory layout

The specification defines a shared scale, element encoding and block size.
Section5.1 explicitly leaves physical layout unspecified: scales may be stored
alongside elements or separately; repeated scales may be compressed. Section4
excludes detailed block-scale computation algorithms from scope.

Consequently, a separate scale plane is an existing legal format alternative,
not a new quantization principle. Compare its live writer, bank mapping,
metadata readiness and delivery against interleaved headers. The specification
does not supply those schedules or establish their energy.

The listed concrete MX formats use32-element blocks with an eight-bit E8M0
scale. A proposed128-element block with a16-bit exponent is not that concrete
MX format. Representation compatibility, physical banking and runtime policy
must therefore be assessed separately.

## Decoded range and scale alphabet

Section5.1 leaves decoded magnitudes above finite Float32 implementation-defined.
A legal scale header therefore does not guarantee a defined finite decoded value.
E8M0 exponents span −127 through 127 (§5.4.1). MXINT8 elements include an implicit
factor $2^{-6}$ (§5.3.4); an unscaled logical integer book needs an explicit frame
translation before claiming MXINT8 compatibility.
