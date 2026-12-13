# The Sparse Abstract Machine

- Citation key: `hsu2023sam`.
- Authors: Olivia Hsu; Maxwell Strange; Ritvik Sharma; Jaeyeon Won; Kunle Olukotun; Joel Emer; Mark Horowitz; Fredrik Kjolstad.
- Version/publication: ASPLOS2023, volume3,710–726; DOI10.1145/3582016.3582051; arXiv2208.14610v2,24March2023.
- Source: [primary record](https://arxiv.org/abs/2208.14610v2).
- Reviewed:13December2026. **Primary abstract and metadata only.** Full text, formal details, implementation and experiments not audited or reproduced.

## Existing direction

SAM supplies a streaming dataflow abstraction for sparse tensor algebra, separates formats from algorithms and supports schedules and hardware optimisations. Its Custard compiler and binding to a streaming simulator make this an existing abstract-machine/compilation comparator, beyond a classification of papers.

## Research boundary

A new apparatus cannot claim that sparse formats, schedules and spatial primitives lack a general representation. The abstract alone does not establish a native numerical-error contract, joint comparison guarantee or the absence of such mechanisms elsewhere in the paper. Primary sections on token semantics, ordering, buffers and simulation are a priority for deeper reading. No compiler, simulator or hardware was executed.
