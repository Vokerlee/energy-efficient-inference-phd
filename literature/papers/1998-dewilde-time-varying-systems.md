# Time-Varying Systems and Computations

- Citation key: `dewilde1998timevarying`.
- Authors: Patrick Dewilde and Alle-Jan van der Veen.
- Publication: Kluwer Academic Publishers, 1998. DOI 10.1007/978-1-4757-2817-0.
- Sources: [original book, Chapter 3](https://sps.ewi.tudelft.nl/pubs/dewildeveen98kluwer.pdf#page=71) and [publisher record](https://link.springer.com/book/10.1007/978-1-4757-2817-0).
- Scope checked: Chapter 3, pp. 58–60, especially the past-to-future block and its factorization after Eq. (3.29).

## Existing apparatus and boundary

An ordered linear computation has a state at each cut. The
Hankel block maps earlier inputs to subsequent outputs with
later inputs set to zero. Its rank is the minimum dimension
of a real linear state, attained by a reachable and observable
realization. The nested response spaces provide the transition
between cuts. The book also identifies approximation in Hankel
norm as an existing subject.

For a fixed tensor schedule, the submatrix of outstanding
output rows against consumed input columns is this Hankel
block, up to indexing and transpose. Use the book for the
real-state dimension result. A finite reachable input set,
its allowable output error, and service-constrained updates
are needed separately to infer a hardware storage budget.
The [matched finite-domain example](../../research/program/COMPOSITION.md#what-a-linear-realization-can-certify)
shows that even equal cut spectra can leave different bit
requirements.
