# Flocq: A Unified Library for Proving Floating-point Algorithms in Coq

- Citation key: `boldo2011flocq`.
- Sylvie Boldo; Guillaume Melquiond. ARITH 2011, pp. 243–252.
- DOI: [10.1109/ARITH.2011.40](https://doi.org/10.1109/ARITH.2011.40).
- [Author PDF](https://guillaume.melquiond.fr/doc/11-arith20-article.pdf).
- Focused reading, 14 December 2026: abstract, introduction, Sections III.C–E;
  current documentation definitions in `Core.FLX`/`Core.FLT` and statement
  `round_FLT_FLX`. Full proofs and later library dependencies were not audited;
  no proof assistant, implementation or experiment was executed.

## Existing numerical abstraction

The framework already separates representable formats from rounding rules and
unifies floating-point, fixed-point and underflow behavior through exponent
functions. Thus a common arithmetic-contract language is established prior.

Normal-range agreement with unbounded precision-fixed rounding has explicit
premises. It supports conditional scale-equivalence reasoning, but does not
prove a new accelerator's reduction order, cost or controller correctness.
Current documentation statements were inspected, not independently rechecked.
