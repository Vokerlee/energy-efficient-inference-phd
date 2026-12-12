# Fast Top-K Similarity Queries Via Matrix Compression

- Citation key: `low2012holder`.
- Authors: Yucheng Low; Alice X. Zheng.
- CIKM2012,2070–2074; [DOI](https://doi.org/10.1145/2396761.2398574).
- [Conference PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2012/01/short_topk.pdf).
- [Extended report MSR-TR-2012-81](https://www.microsoft.com/en-us/research/wp-content/uploads/2012/08/topk.pdf).
- Reviewed12December2026: conference Sections2.1–2.2; extended Sections2.1–2.4,
  including Lemmas2.1–2.2, Theorem2.3 and Corollary2.4. Later experiments,
  parallelization and approximation discussion were not audited or reproduced.

## Mechanism and assumptions

HComp stores hierarchical mixed-norm bounds for blocks of candidate columns.
The query is compressed compatibly; a heap refines promising column ranges
until exact inner products establish the requested top-K. The report treats
nonnegative matrix data, compares the usual dual norm pairs and derives the
best pair for binary vectors. The implemented pair also favors inexpensive
block maxima.

Theorem2.3 uses the maximum column norm to bound every product in a block.
Corollary2.4 permits further compression, trading tighter bounds against
query work. This already supplies hierarchical prepared matrix summaries,
live query summaries and selective exact refinement.

## Use and boundary

Hierarchical norm compression, query-time bounds and refinement are existing
methods, including an explicit bound-cost tradeoff. Their presence does not
establish certified arithmetic for a different native kernel or equal outputs
through a feedback controller. The focused reading does not settle the sharp
loss from interchanging column maximization with a minimum across several
dual norm bounds; that narrower question needs its own proof and prior search.
