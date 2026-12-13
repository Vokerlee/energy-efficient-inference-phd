# Engineering Insights into Biclique Partitions and Fractional Binary Ranks of Matrices

- Citation key: `ghosal2025fractionalbinary`.
- Authors: Angikar Ghosal; Andreas Karrenbauer.
- Publication: SEA2025,Article18; DOI10.4230/LIPIcs.SEA.2025.18.
- Primary: [published text](https://drops.dagstuhl.de/storage/00lipics/lipics-vol338-sea2025/html/LIPIcs.SEA.2025.18/LIPIcs.SEA.2025.18.html).
- Reviewed:14December2026. Focused Introduction and Section2 definitions, LP formulations and the maximal-biclique caveat. Later proofs, code and reported computations not reproduced.

## Relevant existing optimization models

Ordinary binary factorization corresponds to partitioning a binary matrix's
edges into bicliques; Boolean factorization corresponds to covering them.
Their fractional relaxations optimize rectangle weights. The authors use
column generation to study these established combinatorial quantities.
They explicitly warn that maximal bicliques alone can make a partition
formulation infeasible, despite sufficing for covering.

This supplies relevant baselines for selecting positive generator supports.
A fractional objective summing rectangle weights is different from counting
the nonzero vector updates used for each source. Neither that count nor
transition costs, coefficient arithmetic and finite-word stability follow
automatically from a factor-rank optimum. The inspected work does not establish
an adaptive activation algorithm or native accelerator energy saving. Its
large reported searches were not launched here.
