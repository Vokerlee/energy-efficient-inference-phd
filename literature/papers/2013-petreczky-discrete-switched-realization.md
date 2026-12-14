# Realization theory of discrete-time linear switched systems

- Citation key: `petreczky2013switchedrealization`.
- Authors: Mihály Petreczky; Laurent Bako; Jan H. van Schuppen.
- Publication: Automatica49(11),3337–3344,2013; DOI10.1016/j.automatica.2013.07.022.
- Sources: [publisher metadata](https://www.sciencedirect.com/science/article/pii/S0005109813003701); [extended primary text](https://arxiv.org/pdf/1103.1343v2).
- Reviewed14December2026: extended v2 Sections3–4, Definition6, Theorems3–4 and Procedure3; published metadata checked. Numbering follows the extended text, not the shorter journal paper. Full proofs, Hankel construction and algorithms not independently audited or reproduced.

## Existing apparatus and boundary

The paper formalizes state/output behavior under disclosed external switching,
characterizes observability and minimal realization, and gives an unobservable-
subspace reduction. Output-relevant state reduction through products of mode
matrices is therefore established theory.

Its real-state dimension is not a finite-bit storage bound. An application
to numerical controllers must justify the actual reset/hold dynamics, reachable
source set and available switching information. Unknown or source-constrained
switching cannot silently be treated as the paper's arbitrary external input.
Reference acquisition, integer overflow and accelerator cost are additional
obligations; no native numerical or energy guarantee follows from realization.
