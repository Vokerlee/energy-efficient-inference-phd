# Algorithms for Efficient Reproducible Floating Point Summation

- Citation key: `ahrens2020reprosum`.
- Authors: Willow Ahrens; James Demmel; Hong Diep Nguyen.
- Publication: ACM TOMS46(3), Article22, 2020; DOI10.1145/3389360.
- Source: [author PDF](https://willowahrens.net/assets/documents/ahrens_algorithms_2020.pdf), marked “Most up-to-date version: 11/08/2023”. The earlier 2016 technical report is a different version.
- Reviewed: 2026-12-13. Focused Introduction, Sections3.1,4.1–4.3,5.2, Theorem6.1 statement and AppendixA.5 discussion. Full proofs, source and performance not reproduced.

## Mechanism and comparison

A binned accumulator separates primary/carry fields and supports reproducible reduction with a tunable number of bins. Updating its exponent index can discard lower collectors. Conversion to a conventional floating result has its own error bound; the default six-word representation is not universally exact or correctly rounded.

This constrains claims that several retained words or runtime precision adjustment are new. Retaining a multiword state and exporting one rounded word are different numerical interfaces. Reproducibility does not recover the response to a changed set of coefficients from one old weighted sum. Compare actual retained precision, conversion, merge and service costs.

## Limits

The reported cost/error bounds assume the stated IEEE and summand-count conditions. They do not establish tensor-array throughput or energy savings. [ExGEMM](2016-iakymchuk-reproducible-gemm.md) is the existing matrix-product comparator.
