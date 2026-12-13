# Sound Mixed-Precision Optimization with Rewriting

- Citation key: `darulova2018mixedrewriting`.
- Authors: Eva Darulova; Einar Horn; Saksham Sharma.
- Publication: ICCPS 2018, 208–219; DOI 10.1109/ICCPS.2018.00028.
- Primary: [author paper](https://malyzajko.github.io/papers/iccps2018.pdf); [earlier preprint](https://arxiv.org/pdf/1707.02118v1).
- Reviewed: 14 December 2026. Focused Introduction/Section II and Section V-C cost discussion, with Section IV-B/V-B excerpts. The earlier preprint's corresponding overview/tuning/cost sections were also inspected. Full proofs, implementation and experiments were not reproduced.

## Existing apparatus and research boundary

Daisy combines real-equivalent rewrites with sound mixed-precision tuning
under supplied input ranges and a worst-case absolute error requirement.
It explicitly separates guaranteed accuracy from best-effort performance.
Rewriting and type assignment interact; their joint search is separated for
tractability. Casts and operation precision are part of the model.

The cost discussion already targets correct ordering of candidate programs
rather than exact running-time prediction. Thus neither joint numerical
rewriting nor comparison-only performance estimation is a new abstraction
by itself. The inspected work focuses on straight-line kernels, leaving
conditionals, loops and a thorough specialized fixed-point hardware study
outside its evaluation. This scope does not prove that the general apparatus
cannot be extended to those cases, or establish cheap online activation
observers, matrix-panel service costs or device energy guarantees.

The 2017 preprint calls its tool Anton; the 2018 author paper uses Daisy.
These versions must not be silently treated as identical. The initial MPI
PDF URL and some follow-up mirror opens failed; the author mirror's opening
text and cached targeted sections supplied the final-paper reading above.
