# Block Floating Point Interval ALU for Digital Signal Processing

- Citation key: `hattangady2011bfpinterval`.
- Authors: Sandeep Hattangady; William Edmonson; Winser Alexander.
- Publication: Reliable Computing15,69–80,2011. The manuscript was submitted in2009 and accepted in2010.
- Primary: [journal PDF](https://www.reliable-computing.org/reliable-computing-15-pp-069-080.pdf).
- Reviewed:2026-12-13; Sections3–4.4, especially common-exponent definition, conditional scaling, instruction table and synchronized outward rounding. Circuit correctness, synthesis results and performance were not reproduced.

## Established mechanism

The interval ALU detects a block exponent across both endpoint streams and
provides normalization instructions. Conditional scaling responds to overflow,
updates the output exponent and rescales subsequent inputs of iterative work.
Its paired endpoint paths synchronize scaling and handle overflow introduced
by outward rounding. Saturation is excluded because it can underestimate an
enclosure.

## Relevance and boundary

Hardware interval processing, live scale synchronization and their ISA support
are established precedents. Endpoint service, scaling and rounding must be
included when pricing an observer. The examined sections do not give an exact
maximum lossy nearest-even encoding error over a set of floating-point source
words, or certify an adaptive controller's selected format. Published scalar
pipeline throughput does not establish matrix-interface throughput or energy.
