# Data Structures for Mobile Data

- Citation key: `basch1997mobile`.
- Julien Basch; Leonidas J. Guibas; John Hershberger. SODA 1997,
  pp. 747–756, conference version.
- [Inspected primary conference PDF](https://users.cs.fiu.edu/~giri/teach/6405/s04/MobileDataStruct.pdf);
  [conference record](https://www.osti.gov/biblio/471733).
- Focused reading, 15 December 2026: Introduction and illustrative example,
  printed 747–749. Later geometric proofs and the expanded 1999 journal
  version were not audited or reproduced.

## Existing certificate-maintenance apparatus

Kinetic data structures maintain a property through validity certificates,
repairing them when assumptions or motion change. The introduction explicitly
allows partial motion information: a guaranteed validity interval can trigger
later rechecking. Internal maintenance events are distinguished from actual
changes in the property of interest.

Therefore reusing a valid numerical decision until a sound drift bound expires
is an application of an existing apparatus, not a new general principle.
A numerical client still needs a proved error-function regularity bound,
finite-arithmetic accounting and paid drift observations. A sampled slope or
an unobserved trajectory is not a supplied validity guarantee.
