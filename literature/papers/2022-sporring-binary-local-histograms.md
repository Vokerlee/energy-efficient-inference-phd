# Reconstructing Binary Signals from Local Histograms

- Citation key: `sporring2022binaryhistograms`.
- Jon Sporring and Sune Darkner. *Entropy* 24(3), 433, 2022;
  DOI [10.3390/e24030433](https://doi.org/10.3390/e24030433).
- Primary: [published article](https://www.mdpi.com/1099-4300/24/3/433).
- Reviewed 14 December 2026: Introduction, Sections 2–3, equations (6)–(22),
  reconstruction steps and stated complexity; Section 4.1 on constant
  histograms. Later bounds, enumeration and pinned F# implementation were
  not independently audited or reproduced. The PMC reader was inaccessible;
  the publisher full text was read.

## Mechanism and transfer

Binary overlapping histograms are equivalent to window counts. Neighboring
counts constrain entering/leaving symbols, and different signals can share
the entire histogram sequence. Reconstruction and the role of periodic
signals are already studied directly.

This is a strong prior for source legality and ambiguity of activation-count
streams. Producing every compatible signal differs from deciding feasibility
or preserving one controller-cost claim. A count does not determine the
expired source flag needed for a future sliding update. Source-buffer access,
dynamic predicates and hardware observation costs remain explicit obligations.
