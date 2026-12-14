# Cardinality Constrained and Multicriteria (Multi)cut Problems

- Citation key: `bentz2009cardinalitycut`.
- Cédric Bentz, Marie-Christine Costa, Nicolas Derhy and Frédéric Roupin.
  *Journal of Discrete Algorithms* 7(1), 102–111, 2009;
  DOI [10.1016/j.jda.2008.04.004](https://doi.org/10.1016/j.jda.2008.04.004).
- Primary: [author preprint dated 14 November 2007](https://cedric.cnam.fr/~bentzc/Files/JDA_09.pdf).
  [Author institutional record](https://cv.hal.science/marie-christine-costa).
- Reviewed 14 December 2026: abstract, Introduction and Section 2's MinCutCard
  definition, Theorem 1 statement and source Bisection definition. Reduction
  construction, later algorithms and experiments were not audited or reproduced.

## Important distinction for transfer

The inspected cardinality constraint bounds the number of cut **edges** in
an s–t cut, with additional cost criteria. It does not fix how many source
vertices receive a safe/unsafe numerical label. The paper's hardness cannot
be transferred merely because both problems use a cardinality parameter.

For numerical execution analysis, explicitly derive the vertices, edges,
objective, observation constraint and allowable graph class before selecting
an existing cut theorem or solver. No accelerator performance conclusion is
established by this bibliographic comparison.
