# Some simplified NP-complete graph problems

- Citation key: `garey1976simplemaxcut`.
- Authors: M. R. Garey; D. S. Johnson; L. Stockmeyer.
- Theoretical Computer Science 1(3), 237–267, 1976; DOI `10.1016/0304-3975(76)90059-1`.
- [Publisher record and abstract](https://www.sciencedirect.com/science/article/pii/0304397576900591).
- Reviewed 13 December 2026: publisher abstract and indexed primary opening on Simple Max Cut. Direct access to the indexed scans failed; complete reductions were not read or reproduced.
- Updated 14 December 2026: [primary indexed scan](https://www.acs.uwinnipeg.ca/ychen2/journalpapers/Garey-Johnson-2maxsat.pdf),
  Node Cover reduction statement and proof outline near printed pages 260–262.
  OCR omits parts of formulas and diagrams; the complete gadget proof was
  not audited. An alternative PDF downloaded successfully but contained no
  extractable page text, so it did not supply additional proof verification.

The established decision problem remains NP-complete when edge weights are
all one. This supplies the unweighted graph premise for a numerical reduction;
weighted hardness alone would require an additional argument.

The inspected Node Cover section supplies the adjacent independent-set
baseline through set complementation. A numerical request-graph reduction
must still prove its source family, exact cost identity and admissible graph
class. This does not establish hardness for canonical convolution geometry.

A small exhaustive graph check cannot prove NP-hardness. A new application
must separately establish its polynomial encoding and exact objective relation,
without attributing that application to this paper or inferring inapproximability.
