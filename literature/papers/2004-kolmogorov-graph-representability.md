# What Energy Functions Can Be Minimized via Graph Cuts?

- Citation key: `kolmogorov2004graphcuts`.
- Authors: Vladimir Kolmogorov; Ramin Zabih.
- Publication: IEEE TPAMI26(2),147–159,2004; DOI10.1109/TPAMI.2004.1262177.
- Sources: [author PDF](https://www.cs.cornell.edu/~rdz/Papers/KZ-PAMI04.pdf); [author page and prior-work correction](https://pub.ista.ac.at/~vnk/papers/WHAT_ENERGIES.html).
- Reviewed: 13 December 2026; Definition3.1, Theorems4.1–4.2, Section4.1 construction and footnote5. Full necessity/NP-hardness proofs, higher-order construction and implementation not audited.

## Existing apparatus

The pairwise theorem characterises binary energies representable by a minimum cut through the regularity inequality. Unary terms and constant offsets are permitted; represented energies need not be nonnegative. Nonregularity does not make every individual instance hard. Footnote5 already points to label-flip reductions.

The author page explicitly credits older pseudo-Boolean optimisation work, including Hammer1965. Neither graph-cut optimisation nor switching labels to obtain regularity is a new apparatus here.

## Research boundary

Subtracting two nonnegative execution scores creates signed coefficients. Graph topology alone does not determine whether that comparison reduces to a cut. A numerical application must derive its actual guard tables, permitted source domains and resource weights. Abstract optimisation complexity does not establish neural prevalence, reference-acquisition cost or physical energy.
