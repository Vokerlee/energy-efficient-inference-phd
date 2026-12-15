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

## Refreshed boundary and composition comparison

On 15 December 2026, the current [theorem guide](https://flocq.gitlabpages.inria.fr/theos.html)
was reread at `round_generic`, the nearest-tie parameterization and
`round_N_odd`. Generic rounding already fixes representable inputs. The guide
also gives a sufficient double-rounding theorem using an odd-rounded
intermediate at least two radix digits wider, with explicit format premises.
No proof assistant or library implementation was run.

Thus neither separating formats from tie rules nor choosing an intermediate
to preserve later rounding is a new abstraction. The present compatible-menu
question additionally asks for nearest source distortion and specified
receiving-error relations; those premises need their own proof. This
distinction establishes a comparison boundary, not the novelty of a proposed
construction. An optimizer allowed to alter an already representable value
has a different action domain from ordinary format rounding.
