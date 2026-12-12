# A Generic Lazy Evaluation Scheme for Exact Geometric Computations

- Citation key: `pion2006lazyexact`.
- Authors: Sylvain Pion; Andreas Fabri.
- arXiv:cs/0608063v1, 15 August 2006; reviewed preprint version.
- [Primary text](https://arxiv.org/html/cs/0608063v1); [primary PDF mirror](https://cs.nyu.edu/~exact/pap/eval/pion_fabri_generic_eval_for_EGC.pdf).
- Reviewed 13 December 2026: introduction, Section 2.3 and Sections 3.1–4,
  including filtered predicates, Construction_2/update_exact and adaptors.
  Benchmarks, appendix and present CGAL implementation were not audited or reproduced.

## Existing lazy-reference apparatus

Intervals defer exact evaluation until a predicate is unresolved. A retained
DAG stores constructions and operands; exact results are cached and parent
references pruned. Coarser primitive-level nodes reduce arithmetic-node
management overhead. Generic functors support object-level extension.

A shadow controller with deferred reference work therefore instantiates an
existing design principle. Finite native-rounding primitives need suitable
reference functors and sound approximate transfers; their distinction from
exact-real geometry is not proof of missing generic expressiveness. Useful
GEMM summaries, finite-format output cuts, source lifetimes and priced recovery
remain concrete research obligations. Neither an exact implementation nor
speed or memory benefits for neural simulation were reproduced here.
