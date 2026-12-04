# Base-Delta-Immediate Compression: Practical Data Compression for On-Chip Caches

- Citation key: `pekhimenko2012bdi`.
- Authors: Gennady Pekhimenko; Vivek Seshadri; Onur Mutlu; Michael A. Kozuch; Phillip B. Gibbons; Todd C. Mowry.
- Publication: PACT2012; DOI10.1145/2370816.2370870.
- Source: [primary paper](https://users.ece.cmu.edu/~omutlu/pub/bdi-compression_pact12.pdf).
- Reviewed:2026-12-04; focused full text: introduction, Section1.1 and Section7.

## Mechanism and comparison boundary

Small differences from a common base, combined with zero-based immediate values,
compress cache lines with simple reconstruction arithmetic. Decompression latency
and cache-layout support affect system benefit. Fixed-field base-relative coding
is established prior art. A BF16-specific storage experiment must separately
justify its numeric interpretation, exceptional values, metadata, access pattern
and any claim about later quantizer outputs. The paper’s general-purpose cache
simulation does not measure another accelerator’s energy or reader throughput.
