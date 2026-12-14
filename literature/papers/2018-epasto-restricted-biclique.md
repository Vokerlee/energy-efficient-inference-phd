# Efficient Approximation for Restricted Biclique Cover Problems

- Citation key: `epasto2018restricted`.
- Alessandro Epasto; Eli Upfal. Algorithms 11(6), 84, 2018.
- DOI: `10.3390/a11060084`;
  [primary paper](https://www.mdpi.com/1999-4893/11/6/84).
- Reviewed 14 December 2026: Introduction and Section 2.1, Problem 1.
  Approximation proofs, stochastic-model results and implementations not audited.

## The restriction must match the hardware model

The inspected decision model limits how many covering bicliques contain
each vertex, together with a bound on the total number of bicliques.
It does not impose the two side-size capacities of a native matrix primitive.

The work is a useful existing constrained-cover comparator. Its approximation
or hardness results cannot be transferred from the word “restricted” alone.
Active-coordinate incidence, padded physical slots and the number of retained
tensor presentations also measure different costs; a cover optimum does not
automatically price them.
