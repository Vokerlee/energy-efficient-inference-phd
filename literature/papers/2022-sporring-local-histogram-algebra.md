# An Algebra for Local Histograms

- Citation key: `sporring2022histogramalgebra`.
- Jon Sporring and Sune Darkner. *Frontiers in Computer Science* 4,
  939563, 17 November 2022; DOI 10.3389/fcomp.2022.939563.
- Primary: [published article](https://www.frontiersin.org/journals/computer-science/articles/10.3389/fcomp.2022.939563/full).
- Reviewed 14 December 2026: abstract, Introduction, Sections 2–4 definitions
  and explanatory text, including overlap partitioning and the sifting
  algorithm discussion. Some displayed expressions were absent in web text;
  their exact formulas and Section 5 proof were not audited. Code and
  experiments were not reproduced.

## Mechanism and transfer

The article already formalizes local histograms on arbitrary overlapping
discrete domains by partitioning them into disjoint regions. It studies
compatible histograms and functions and supplies a reconstruction algorithm;
search size depends on the geometry and sweep order.

Thus a generic algebra of overlapping activation histograms is not an absent
abstraction. A useful numerical-system contribution would need an additional
result: an affordable sufficient observer, a native execution-cost certificate,
or a service-aware construction under explicit source and query contracts.
Reconstruction itself is unnecessary when only one cost comparison is asked.
Native rounding, changing predicates and memory deadlines are separate issues.
