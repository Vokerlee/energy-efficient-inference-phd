# Minimization of Symbolic Transducers

- Citation key: `saarikivi2017symbolicminimization`.
- Authors: Olli Saarikivi; Margus Veanes.
- Publication: Computer Aided Verification, 2017; DOI 10.1007/978-3-319-63390-9_10.
- Sources: [primary paper](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/05/cav17paper.pdf); [publisher institution record](https://www.microsoft.com/en-us/research/publication/minimization-symbolic-transducers/).
- Reviewed 14 December 2026: Introduction, Sections 4–6, Theorems 2–5 and their local proof discussion; Section 7 implementation opening. Earlier normalization proofs, experiments and complete implementation were not independently audited or reproduced.

- Refreshed 15 December 2026: integer/modulo-predicate example;
  Theorem 4/local proof, transition-formula cost discussion and the
  register-invariant opening. No new implementation or experiment audit.

## Existing apparatus and transfer boundary

Symbolic state reduction is established. Theorem 4 guarantees minimality for
deterministic symbolic finite transducers; general transducers with registers
receive a semantics-preserving reduction, not that same minimality guarantee.
Section 6 strengthens reductions using reachable register invariants.
Integer predicates with constant-modulus operations are already admitted.
The authors separate state minimality from minimizing transition guards and
output formulas, whose cost depends on the predicate algebra.

Consequently, a numerical-controller contribution needs concrete rounded
transition semantics, valid input histories and a demonstrated preservation
contract. Register values and control locations must not be conflated when
counting retained information. This paper is a strong prior for symbolic
refinement and composition, rather than evidence that numerical observation
requires a new general minimization theory. Host acquisition and target resource
costs remain separate application obligations.
