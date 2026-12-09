# Alternative Bases for New Fast Matrix Multiplication Algorithms

- Citation key: `holtz2025alternativebases`.
- Authors: Olga Holtz; Abraham Hsu; Yoav Moran; Oded Schwartz; Gal Wiernik.
- Version: ACDA2025,322–334; reviewed publisher DOI10.1137/1.9781611979084.24 (online12March2026).
- Source: [primary text](https://www.cs.huji.ac.il/~odedsc/papers/ACDA25-AB-New-MM.pdf).
- Reviewed:2026-12-09. Focused primary reading of Sections2.2/3.1 and5's recursion-cost discussion; algorithms, proof details and implementations not reproduced.

## Mechanism and comparison boundary

Optimizes alternative-basis encoding/decoding and recursion order to reduce
linear-operation and communication costs. Sparsification is preprocessing;
its basis search uses Z3, and recursive ordering uses dynamic programming.
Thus optimizing more than bilinear rank, or automatically simplifying a
prepared transform, is already established work.

A narrow integer-filter comparison must additionally specify coefficient
alphabets, current source-range admission, scale groups, prepared-bank costs
and finite accumulation. Those are different constraints from sparse basis
preparation. The inspected sections do not instantiate such a live source
controller; this is a reading boundary, not proof of absence throughout the
paper or of new priority. Reported speedups and optimality results were not
independently validated.
