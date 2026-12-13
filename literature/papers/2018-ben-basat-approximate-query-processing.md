# Approximate Query Processing over Static Sets and Sliding Windows

- Citation key: `benbasat2018approximatequery`.
- Ran Ben Basat; Seungbum Jo; Srinivasa Rao Satti; Shubham Ugare.
- ISAAC 2018, LIPIcs 123, 54:1–54:12;
  [publisher](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ISAAC.2018.54).
- Reviewed 13 December 2026: primary definitions on page 54:2, Section 2.1
  through Theorems 4–5 and their proof text. Later query variants, sliding-window
  constructions, full proof dependencies and implementations were not audited
  or reproduced.

## Existing state–accuracy apparatus

The paper distinguishes approximation in a query position from approximation
in the returned rank. For result-error rank queries on bit strings, it derives
space bounds and succinct structures using block sampling and rank/select
support. Time statements use the stated word-RAM assumptions.

Thus an additive accuracy versus retained-state frontier for rank or suffix-count
queries is established, not a new consequence of calling those counts numerical
summaries. A native arithmetic construction that reduces to such queries must
show its rounding identity, admissible contexts, error conversion and available
source information. One-sided strict rank error is not automatically a symmetric
floating-point tolerance. Bit-space and constant-time RAM guarantees do not price
accelerator ports, physical packing or reference preparation. No native rounding
or hardware claim follows from the inspected theorem alone.
