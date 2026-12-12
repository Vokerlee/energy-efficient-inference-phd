# I/O Complexity: The Red-Blue Pebble Game

- Citation key: `hong1981pebble`.
- Authors: Jia-Wei Hong; H. T. Kung.
- Version: STOC 1981, pages 326–333.
- Source: [primary text](https://www.eecs.harvard.edu/~htk/publication/1981-stoc-hong-kung.pdf).
- Reviewed: 2026-12-12, focused Introduction and Section 2, rules R1–R4 and the two-level-memory interpretation; original results not reproduced.

## Established apparatus and comparison boundary

Describes computation and data movement on a DAG using fast/slow-memory
pebbles and rules for loading, storing, computing and deleting values.
It provides a foundational abstraction for I/O lower bounds, rather than
counting arithmetic alone.

Memory–recomputation reasoning and architecture-independent I/O limits are
therefore established. The inspected game treats graph values as words;
partial numerical descriptions and future refinement demands require a
specified encoding or state extension. Such an extension is not automatically
a new theory. New work must show a substantive bound or construction beyond
renaming pebble states. Different graph decompositions, finite arithmetic and
physical transaction sizes remain explicit application assumptions.
