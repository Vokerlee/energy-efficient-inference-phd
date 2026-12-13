# Improving the Performance of Runtime Parallelization

- Citation key: `leung1993inspector`.
- Authors: Shun-Tak Leung; John Zahorjan.
- Publication: PPoPP 1993, 83–91; [DOI](https://doi.org/10.1145/155332.155341).
- Primary read: [UW-CSE-92-10-05, revised February 1993](https://dada.cs.washington.edu/research/tr/1992/10/UW-CSE-92-10-05.pdf).
- Reading: title page, abstract and Introduction Sections 1.1–1.3, 2026-12-14. Later algorithm proofs and experiments not audited; publisher full text was inaccessible.

## Mechanism and transfer

Runtime inspection derives a schedule that an executor subsequently follows.
The paper explicitly considers inspector overhead, parallel inspection and
reuse when dependence structure remains unchanged. Minimum schedule depth is
not asserted to guarantee minimum wall time.

This is foundational prior for separating numerical-observation metadata from
operand execution. Such staging is not new by itself. A numerical application
must justify the observation representation, source versions, view semantics,
retention and total inspection cost. Input-dependent activation statistics
cannot simply inherit reuse across invocations from an unchanged structural
dependence pattern. A small header also does not remove its acquisition work.
