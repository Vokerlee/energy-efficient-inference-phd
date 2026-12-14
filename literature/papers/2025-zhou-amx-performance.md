# Performance Analysis of the Apple AMX Matrix Accelerator

- Citation key: `zhou2025amx`.
- Jonathan Zhou; MIT Master of Engineering thesis, September 2025.
- [Primary thesis](https://commit.csail.mit.edu/papers/2025/Jonathan_Zhou_SB_Thesis.pdf).
- Reviewed 14 December 2026: Sections 5.1.4–5.1.5 and conclusion limitations.
  Code, measurements, fitted latency model and speedups not reproduced.

## Existing implementation and interface boundary

The thesis uses masked outer products and overlapping output tiles to handle
dimensions not divisible by eight without a separate scratch-copy path.
The construction relies on lane masks and preservation of existing output
register contents. It is concrete prior art for overlap-based matrix layouts.

Its primitive is not a full fixed-width matrix-vector issue with an obligatory
128-scalar return. Overlap, masking, output storage and throughput therefore
need separate interface assumptions before transfer. The thesis also identifies
instruction ordering, contention and output-register throughput as limitations
of its simplified timing model. A smaller tile count alone is not a timing
or energy model for another accelerator.
