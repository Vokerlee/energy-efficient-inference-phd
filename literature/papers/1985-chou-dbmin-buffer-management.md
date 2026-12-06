# An Evaluation of Buffer Management Strategies for Relational Database Systems

- Citation key: `chou1985dbmin`.
- Authors: Hong-Tai Chou; David J. DeWitt.
- Publication: VLDB 1985, pp. 127–141.
- Source: [primary proceedings PDF](https://www.vldb.org/conf/1985/P127.PDF).
- Reviewed: 2026-12-06. Status: **full-text focused reading**, sections 2.3, 3.1–3.2.

## Mechanism and relevance

The query-locality model separates access patterns from replacement policy.
For repeatedly scanned data exceeding available buffers, the authors recommend
MRU rather than LRU. They explain the poor reuse behavior of ordinary LRU on
cyclic scans and use access-pattern knowledge in DBMIN buffer allocation.

This is a strong established control for our repeated equal-size weight-context
scans. Do not claim a new replacement algorithm when applying MRU to that trace.
The finite cold-start miss formula and physical-slot checks in our experiments
are local specializations; the paper is not cited as containing our formula.

## Transfer limits

Database throughput results do not establish accelerator energy or cycles.
Our inference comparison must separately charge source retention, scale metadata,
result state and array programming. MRU's cyclic-scan suitability does not imply
optimality on arbitrary activation-dependent sparse traces or unequal blocks.
