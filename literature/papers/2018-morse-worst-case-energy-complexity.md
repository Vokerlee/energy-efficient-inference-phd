# On the limitations of analysing worst-case dynamic energy of processing

- Citation key: `morse2018wcec`.
- Authors: Jeremy Morse; Steven Kerrison; Kerstin Eder.
- ACM Transactions on Embedded Computing Systems 17(3), article 59, 2018; DOI `10.1145/3173042`.
- [Pinned author preprint v3, 12 May 2017](https://arxiv.org/html/1603.02580v3).
- Reviewed 13 December 2026: introduction, Section 4 model and Section 5 MAXSAT2 reduction text/Algorithm 1. Hardware evaluation, Section 6 proof and implementation not reproduced.

The branch-free circuit-switching model maximizes successive output-word
Hamming distances. Fixed instruction count does not remove data-dependent
resource-analysis hardness; the reduction embeds clause satisfaction.

General worst-case cost hardness and incompatible local maxima are therefore
prior. A quantizer-specific result needs additional numerical restrictions
or tractability conditions. This switching model does not establish energy
prices or inapproximability for a fixed low/high fallback-count family.
